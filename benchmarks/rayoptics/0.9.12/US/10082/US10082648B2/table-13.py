"""US10082648B2/table-13: wide-angle lens, 7 elements, 6.26 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.838, 4.07, (1.58313, 59.5)),  # 1
    (2.767, 3.553, None),
    (-9.748, 2.36, (1.8208, 42.7)),
    (-7.041, 0.452, None),
    (0.0, 3.519, None),  # 5: stop
    (-21.951, 1.424, (1.55032, 75.5)),
    (-8.208, 2.096, None),
    (10.873, 3.676, (1.55032, 75.5)),
    (-32.839, 0.05, None),
    (-56.671, 1.0, (1.84666, 23.8)),  # 10
    (8.367, 3.259, (1.7725, 49.6)),
    (124.293, 0.1, None),
    (7.775, 2.43, (1.7725, 49.6)),
    (15.057, 3.0, None),
    (0.0, 1.9, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -6.89798e-04, -2.32004e-05, 6.59414e-07, -4.66118e-09),
    2: (-1.0, -4.96111e-04, -1.16038e-04, 6.549e-06, -4.9158e-08),
    3: (-1.0, -1.45785e-03, -8.37288e-05, 4.66001e-08, -3.99011e-07),
    4: (-1.0, -9.21826e-04, -2.13943e-05, -1.49741e-06, 2.91835e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

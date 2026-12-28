"""US10082648B2/table-17: wide-angle lens, 8 elements, 6.26 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.26, 4.07, (1.58313, 59.5)),  # 1
    (3.081, 3.579, None),
    (-10.417, 2.36, (1.91082, 35.3)),
    (-9.252, 0.571, None),
    (-5.782, 2.066, (1.55032, 75.5)),  # 5
    (-8.688, 0.05, None),
    (53.769, 3.0, (1.55032, 75.5)),
    (-9.907, 0.85, None),
    (0.0, 4.441, None),  # 9: stop
    (10.713, 4.792, (1.55032, 75.5)),  # 10
    (-16.979, 0.165, None),
    (-15.718, 1.0, (1.84666, 23.8)),
    (13.53, 3.449, (1.7725, 49.6)),
    (-51.443, 0.1, None),
    (8.178, 2.43, (1.7725, 49.6)),  # 15
    (18.668, 3.046, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -5.72301e-04, -1.7882e-05, 4.64073e-07, -3.1669e-09),
    2: (-1.0, -3.69277e-04, -5.68434e-05, 2.03815e-06, 1.39353e-07),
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

"""US9618731B2/data-4: wide-angle lens, 6 elements, 2.48 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.48 / 2.88
HALF_FIELD = 51.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.48, 0.6, (1.6968, 55.5)),  # 1
    (3.579, 1.34, None),
    (7.703, 0.5, (1.6935, 53.2)),
    (2.284, 1.4, None),
    (12.052, 1.72, (1.70154, 41.2)),  # 5
    (-12.052, 0.06, None),
    (0.0, 2.31, None),  # 7: stop
    (9.461, 2.27, (1.59201, 67)),
    (-3.394, 0.1, None),
    (8.922, 2.2, (1.48749, 70.2)),  # 10
    (-6.104, 0.45, (1.95906, 17.5)),
    (126.862, 3.78, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.89811e-03, -3.19022e-04, 0.0, 0.0),
    4: (0.0, -4.6959e-04, 9.20615e-04, -2.31641e-04, -6.94765e-05),
    8: (0.0, -2.84486e-03, 1.65312e-04, 0.0, 0.0),
    9: (0.0, 3.59159e-03, -9.10774e-06, 3.06456e-05, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US10698183B2/table-6: wide-angle lens, 7 elements, 4.958 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.958 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.257, 1.994, (1.77377, 47.2)),  # 1
    (2.732, 2.689, None),
    (-5.319, 2.345, (1.95375, 32.3)),
    (-7.257, -0.246, None),
    (0.0, 1.455, None),  # 5: stop
    (1209.481, 4.003, (1.90366, 31.3)),
    (-15.648, 0.105, None),
    (0.0, 0.828, None),
    (8.942, 4.003, (1.4971, 81.6)),
    (-10.203, 0.105, None),  # 10
    (-101.914, 0.632, (1.84666, 23.8)),
    (8.111, 3.698, (1.4971, 81.6)),
    (-11.646, -0.673, None),
    (0.0, 1.919, None),
    (9.081, 2.267, (1.55332, 71.7)),  # 15
    (14.492, 3.907, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1975, -1.95794e-03, -2.59403e-05, 2.86594e-06, -7.64117e-08, 6.77581e-10),
    2: (-0.6714, -2.68881e-03, -6.9974e-05, 3.64073e-05, -4.75724e-06, 3.99783e-07),
    9: (0.0, -1.19557e-04, 6.14423e-06, 7.61944e-07, -3.46679e-08, 7.48091e-10),
    10: (0.0, 5.0746e-04, 1.65691e-05, 2.89317e-07, -8.17899e-09, 5.1057e-10),
    15: (0.0, -1.06898e-03, 2.44815e-05, -1.50059e-06, 5.78279e-08, -7.12154e-10),
    16: (0.0, -2.02213e-03, 4.43963e-05, -1.63109e-06, 6.26059e-08, -7.86905e-10),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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

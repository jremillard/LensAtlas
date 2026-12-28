"""US9122040B2/table-13: wide-angle lens, 13 elements, 4.28 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.556, 2.0, (1.7725, 49.6)),  # 1
    (20.899, 0.2, None),
    (28.869, 1.854, (1.6935, 53.2)),
    (14.454, 5.882, None),
    (27.128, 1.3, (1.83481, 42.7)),  # 5
    (10.531, 2.521, None),
    (19.785, 3.239, (1.84666, 23.8)),
    (-299.469, 1.0, (1.497, 81.6)),
    (8.028, 6.399, None),
    (-11.451, 1.2, (1.84666, 23.8)),  # 10
    (-16.384, 0.0, None),
    (-60.15, 2.183, (1.8042, 46.5)),
    (-20.674, 0.1, None),
    (12.066, 3.858, (1.5168, 64.2)),
    (-31.02, 1.5, None),  # 15
    (0.0, 5.442, None),  # 16: stop
    (-8.631, 0.8, (1.69895, 30)),
    (45.655, 2.624, (1.497, 81.6)),
    (-10.592, 0.257, None),
    (11.267, 3.17, (1.85135, 40.1)),  # 20
    (-28.069, 0.8, None),
    (46.443, 0.8, (1.90366, 31.3)),
    (6.967, 4.006, (1.48749, 70.4)),
    (-18.808, 3.5, None),
    (0.0, 1.05, (1.51633, 64.1)),  # 25
    (0.0, 2.390227, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.855e-04, -1.162e-06, 5.208e-09, -1.299e-11),
    4: (0.0, 1.524e-04, -1.336e-06, 4.855e-10, -2.753e-12),
    20: (0.0, -4.937e-05, 2.03e-06, -3.32e-08, 2.404e-09),
    21: (0.0, 2.683e-04, 1.13e-06, -5.403e-08, 3.903e-09),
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

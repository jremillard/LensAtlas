"""US9291800B2/example-9: wide-angle lens, 7 elements, 2.03 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 2.03 / 1.85
HALF_FIELD = 59.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.45, 1.2, (1.585, 30)),  # 1
    (20.25, 3.97, None),
    (13.048, 0.8, (1.72916, 54.7)),
    (5.418, 2.52, None),
    (6.75, 0.8, (1.55332, 71.7)),  # 5
    (2.058, 2.98, None),
    (19.995, 4.45, (2.00069, 25.5)),
    (-18.928, 2.17, None),
    (0.0, 1.51, None),  # 9: stop
    (12.487, 2.34, (1.55332, 71.7)),  # 10
    (-3.752, 0.8, (1.92286, 18.9)),
    (-8.215, 0.1, None),
    (29.915, 2.89, (1.58313, 59.4)),
    (-3.987, 3.9, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 15
    (0.0, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.94531, -3.09257e-04, -1.06411e-04, 7.59464e-06, -2.37906e-07, 3.10972e-09),
    6: (-0.958691, 2.22709e-04, -3.93665e-04, 1.76771e-05, -3.48121e-07, 1.37046e-08),
    13: (-110.719, -2.05379e-03, -8.73467e-05, 1.10319e-06, -1.01202e-06, 6.39237e-09),
    14: (-3.2512, -3.44869e-03, 4.4233e-05, 3.41073e-06, -9.32801e-07, 1.92139e-08),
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

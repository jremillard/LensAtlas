"""US10698183B2/table-36: wide-angle lens, 7 elements, 4.935 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.935 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.4, 1.36, (1.77377, 47.2)),  # 1
    (3.662, 3.32, None),
    (0.0, 0.66, None),  # 3: stop
    (-7.18, 0.82, (1.51742, 52.2)),
    (32.3, 6.51, (2.001, 29.1)),  # 5
    (-14.15, -0.43, None),
    (0.0, 0.63, None),
    (10.35, 5.0, (1.4971, 81.6)),
    (-11.02, 0.79, None),
    (42.8, 0.8, (1.94595, 18)),  # 10
    (9.3, 4.56, (1.55032, 75.5)),
    (-14.27, 2.25, None),
    (17.37, 2.93, (1.83441, 37.3)),
    (25.21, 3.353, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.0, -2.2569e-03, 1.0703e-04, -3.0437e-06, 5.474e-08, -4.7288e-10),
    2: (-1.0, -3.1064e-03, 2.4371e-04, -8.5584e-06, 2.8519e-07, 5.7141e-09),
    8: (0.0, -2.1874e-04, 3.6765e-06, -9.604e-08, 3.249e-09, -1.4551e-11),
    9: (0.0, 4.3019e-04, -8.4337e-07, 8.6037e-08, -2.6323e-09, 8.5694e-11),
    13: (0.0, 7.2584e-05, -7.2405e-06, 6.2897e-08, -6.0759e-09, 1.7485e-10),
    14: (0.0, -1.4975e-04, -1.0876e-05, -1.9659e-07, 6.2407e-09, 1.1804e-10),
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

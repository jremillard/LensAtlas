"""US9291798B2/example-11: wide-angle lens, 6 elements, 5.759 mm, f/2.61. RayOptics 0.9.12.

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
EPD = 5.759 / 2.61
HALF_FIELD = 45.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.645, 0.565, (1.5438, 55.57)),  # 1
    (18.893, 0.032, None),
    (0.0, 0.514, None),  # 3: stop
    (68.525, 0.39, (1.6355, 23.91)),
    (6.299, 0.13, None),  # 5
    (9.539, 0.921, (1.5346, 56.16)),
    (-10.065, 0.762, None),
    (-2.63, 1.024, (1.5346, 56.16)),
    (-1.586, 0.03, None),
    (7.455, 0.7, (1.6355, 23.91)),  # 10
    (4.517, 0.414, None),
    (4.968, 0.934, (1.5346, 56.16)),
    (2.042, 1.0, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.636, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.343e-05, -2.066e-03, 1.401e-03, -1.297e-03, 0.0, 0.0),
    2: (0.0, -3.91e-03, -3.476e-03, -7.714e-04, -8.181e-04, 0.0, 0.0),
    4: (0.0, -1.396e-02, -6.107e-03, 6.014e-04, -1.181e-03, 0.0, 0.0),
    5: (0.0, -9.859e-03, 1.527e-03, -9.641e-04, 6.941e-05, 0.0, 0.0),
    6: (0.0, -8.799e-03, 2.118e-03, 1.897e-04, -9.219e-05, 0.0, 0.0),
    7: (0.0, -4.773e-03, -1.361e-03, -1.95e-04, -4.487e-05, 0.0, 0.0),
    8: (0.0, 2.518e-03, 2.815e-03, 1.128e-04, -1.134e-04, 0.0, 0.0),
    9: (-2.422, -2.843e-02, 5.152e-03, -4.842e-04, 7.897e-05, -3.041e-06, 3.546e-08),
    10: (0.0, -5.843e-03, -2.899e-04, -7.986e-06, 1.285e-06, 1.488e-07, -3.481e-08),
    11: (0.0, -1.01e-02, -1.417e-04, 2.549e-05, -1.525e-06, 1.974e-08, -3.768e-10),
    12: (0.0, -1.775e-02, 5.175e-04, 5.221e-06, -3.995e-07, 7.138e-09, -2.883e-10),
    13: (-4.772, -8.886e-03, 4.875e-04, -2.013e-05, 4.873e-07, -7.89e-09, 9.866e-11),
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

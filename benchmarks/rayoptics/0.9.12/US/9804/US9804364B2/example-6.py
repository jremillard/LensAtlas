"""US9804364B2/example-6: wide-angle lens, 6 elements, 3.449 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.449 / 2.24
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-9.08, 0.5, (1.5438, 55.57)),  # 1
    (-3.94, 0.023, None),
    (0.0, 0.017, None),  # 3: stop
    (7.354, 0.585, (1.5438, 55.57)),
    (-2.843, 0.02, None),  # 5
    (2.974, 0.3, (1.6349, 23.97)),
    (1.507, 0.445, None),
    (5.286, 0.38, (1.6349, 23.97)),
    (3.746, 0.219, None),
    (-4.707, 0.95, (1.5346, 56.16)),  # 10
    (-0.984, 0.08, None),
    (3.623, 0.63, (1.5346, 56.16)),
    (0.95, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.576, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.258e-02, 1.988e-02, -2.546e-03, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.477e-02, -2.175e-02, 2.808e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.822e-02, -8.346e-02, 4.646e-02, -2.466e-02, 0.0, 0.0, 0.0),
    5: (5.005, 2.885e-02, -1.003e-01, 8.788e-02, -1.99e-02, 0.0, 0.0, 0.0),
    6: (0.0, -8.017e-02, -2.37e-03, -2.737e-02, 6.448e-02, -2.433e-02, 0.0, 0.0),
    7: (-3.256, -3.089e-02, 6.957e-02, -9.219e-02, 6.386e-02, -1.598e-02, 0.0, 0.0),
    8: (0.0, -9.818e-02, 1.844e-02, 4.098e-02, -2.547e-02, 4.259e-03, 0.0, 0.0),
    9: (0.0, -7.148e-02, 1.222e-02, 3.628e-03, -1.242e-03, 2.47e-05, 0.0, 0.0),
    10: (0.0, 5.431e-02, 4.661e-04, -1.361e-02, 6.836e-03, -9.821e-04, 0.0, 0.0),
    11: (-3.537, -8.332e-02, 5.415e-02, -2.359e-02, 1.027e-02, -1.633e-03, -8.706e-05, 2.771e-05),
    12: (0.0, -8.4e-02, 1.216e-02, -6.086e-04, 3.063e-05, -1.139e-05, 1.948e-06, -1.263e-07),
    13: (-4.723, -4.341e-02, 1.115e-02, -2.597e-03, 3.929e-04, -3.28e-05, 1.112e-06, 0.0),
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

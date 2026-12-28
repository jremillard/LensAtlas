"""US10409040B2/embodiment-2: miniature camera lens, 6 elements, 3.799 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.799 / 2.1
HALF_FIELD = 38.225

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.785, 0.24, (1.6355, 23.97)),
    (1.742, 0.048, None),
    (1.699, 0.564, (1.5891, 61.25)),
    (-12.112, 0.636, None),  # 5
    (28.475, 0.23, (1.651, 21.51)),
    (4.773, 0.385, None),
    (-2.501, 0.396, (1.8014, 45.45)),
    (-1.505, 0.035, None),
    (5.518, 0.553, (1.5352, 56.09)),  # 10
    (5.506, 0.633, None),
    (-7.439, 0.3, (1.5352, 56.09)),
    (2.7, 0.197, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-21.79, -2.8011e-02, -5.0947e-02, -1.5976e-02, 5.9971e-02, 8.9523e-03, -8.1304e-02, 4.6243e-02),
    3: (-9.9535, -7.7485e-02, 1.9176e-02, -3.2872e-02, 5.6497e-02, -6.803e-02, 3.8661e-02, -3.3948e-03),
    4: (-6.8925, 3.0968e-02, 6.0266e-02, -2.9913e-02, 1.2754e-03, -7.4376e-03, 1.3337e-02, -4.6172e-03),
    5: (0.0, -2.0311e-02, 2.8288e-02, -7.9247e-04, -2.2397e-03, 5.2069e-03, -2.3537e-02, 1.2677e-02),
    6: (0.0, -2.7995e-01, 3.8729e-02, 5.7718e-02, -6.2941e-02, 1.8407e-04, 4.5035e-02, -2.1557e-02),
    7: (0.0, -2.4124e-01, 7.5119e-02, -1.1618e-02, 5.976e-03, 3.1369e-04, -1.7482e-03, 1.8864e-03),
    8: (2.0843, 5.6299e-02, -6.5466e-03, 1.9221e-02, 1.2983e-03, -3.0522e-03, -4.5484e-04, 5.5778e-04),
    9: (-3.2869, -4.8046e-02, 2.9931e-02, 9.7134e-03, -2.7398e-03, -3.9445e-04, 1.8684e-04, -1.3826e-04),
    10: (0.0, -2.3746e-02, 2.9509e-03, -4.7974e-03, 5.2465e-04, 1.5225e-04, -7.0656e-07, -1.5703e-05),
    11: (0.0, -2.6912e-02, 5.6093e-03, -8.3789e-04, 9.7116e-05, 6.4311e-06, -6.3301e-06, 3.0719e-07),
    12: (6.8119, -7.1604e-02, 1.8894e-02, 1.0523e-03, -3.2459e-04, -3.4895e-05, -1.6986e-06, 1.1001e-06),
    13: (-14.262, -4.9752e-02, 9.7815e-03, -8.6134e-04, -4.6309e-05, 3.0196e-06, 1.0221e-06, -3.636e-08),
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

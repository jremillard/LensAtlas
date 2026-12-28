"""US11106008B2/embodiment-3: miniature camera lens, 7 elements, 3.747 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 3.747 / 1.6
HALF_FIELD = 41.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.188, None),  # 1: stop
    (3.157, 0.472, (1.5473, 55.81)),
    (7.79, 0.251, None),
    (8.36, 0.701, (1.5473, 55.81)),
    (-7.904, 0.122, None),  # 5
    (2.75, 0.213, (1.6464, 23.54)),
    (2.329, 0.26, None),
    (-58.268, 0.33, (1.5473, 55.81)),
    (9.365, 0.265, None),
    (-1.858, 0.328, (1.6464, 23.54)),  # 10
    (-3.403, 0.064, None),
    (1.067, 0.707, (1.5473, 55.81)),
    (2.773, 0.929, None),
    (10.194, 0.16, (2.1171, 18.05)),
    (3.391, 0.295, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.236, -2.2368e-02, 4.582e-02, -7.9656e-02, 1.0456e-01, -6.9809e-02, 1.9488e-02, -1.7941e-03, -1.5203e-03, 8.2946e-04),
    3: (29.017, 2.0288e-02, 1.9205e-02, 3.04e-02, -9.6014e-03, -1.0525e-02, -3.1418e-03, 1.1933e-03, 1.0261e-03, -4.3639e-04),
    4: (32.738, -7.9082e-03, 2.9819e-02, 2.759e-02, -4.1034e-02, 1.7245e-02, -4.7421e-03, -2.3995e-03, 4.9474e-03, -2.1009e-03),
    5: (19.312, -2.0128e-01, 2.0914e-01, -1.5441e-01, 1.0865e-01, -5.5018e-02, 8.7779e-03, 2.0557e-04, 1.3934e-03, 2.3723e-04),
    6: (-9.4502, -2.4533e-01, 2.3344e-01, -3.0551e-01, 2.8222e-01, -1.4753e-01, 2.4605e-02, 2.1806e-02, -1.2626e-02, 1.9406e-03),
    7: (1.4241, -1.2183e-01, 1.3904e-01, -3.5706e-01, 4.7903e-01, -3.6204e-01, 1.451e-01, -2.7047e-02, 2.6992e-03, -5.8911e-04),
    8: (-26.694, -3.6674e-02, 1.0229e-02, 2.9322e-03, 2.3132e-02, -2.6337e-02, 1.8252e-03, 4.661e-03, 3.003e-03, -2.1197e-03),
    9: (-72.604, -1.1317e-01, 6.4456e-02, -8.9057e-02, 3.1697e-02, 2.0616e-02, -1.2057e-02, 3.1383e-03, -1.8031e-03, 4.9e-04),
    10: (-41.361, 7.1618e-02, -3.1156e-02, -9.7772e-02, 1.343e-01, -6.3795e-02, 1.0515e-02, -3.0207e-05, 2.3807e-04, -1.6362e-04),
    11: (1.448, 6.5832e-02, -8.573e-02, 8.1111e-02, -3.6914e-02, 1.1011e-02, -2.0789e-03, 7.7502e-06, -4.7921e-05, 2.9707e-05),
    12: (-8.1794, 1.0162e-01, -1.1221e-01, 6.6214e-02, -2.8155e-02, 6.5728e-03, -4.4853e-04, -4.1504e-05, -1.8948e-05, 4.7136e-06),
    13: (-28.629, 7.4498e-02, -4.1565e-02, 7.8011e-03, -6.1149e-04, 1.6611e-05, -4.6528e-06, -3.3755e-07, -4.4425e-08, 2.3806e-08),
    14: (9.9628, -2.088e-01, 7.9005e-02, -1.4939e-02, 1.4045e-03, -3.7697e-05, -4.0129e-06, 3.1631e-07, 5.8783e-09, -1.2498e-09),
    15: (-0.13741, -1.9252e-01, 8.3866e-02, -2.7378e-02, 6.0758e-03, -8.3272e-04, 6.53e-05, -2.7854e-06, 8.017e-08, -2.3552e-09),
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

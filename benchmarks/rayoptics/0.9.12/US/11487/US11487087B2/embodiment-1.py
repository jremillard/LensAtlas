"""US11487087B2/embodiment-1: miniature camera lens, 8 elements, 4.34 mm, f/1.48. RayOptics 0.9.12.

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
EPD = 4.34 / 1.48
HALF_FIELD = 42.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.412, None),  # 1: stop
    (2.71, 0.509, (1.545, 55.81)),
    (3.717, 0.038, None),
    (2.333, 0.282, (1.6701, 19.39)),
    (2.204, 0.286, None),  # 5
    (3.461, 0.335, (1.6359, 23.82)),
    (2.575, 0.059, None),
    (3.26, 0.554, (1.545, 55.81)),
    (15.361, 0.175, None),
    (4.346, 0.25, (1.545, 55.81)),  # 10
    (5.603, 0.482, None),
    (2.96, 0.334, (1.5661, 37.71)),
    (1.657, 0.151, None),
    (1.737, 0.592, (1.545, 55.81)),
    (-8.846, 0.666, None),  # 15
    (-19.736, 0.33, (1.5346, 55.69)),
    (2.406, 0.303, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.4818, 7.2186e-05, -1.9631e-02, 4.4931e-02, -6.0579e-02, 5.0793e-02, -2.7249e-02, 9.1183e-03, -1.7251e-03, 1.4004e-04),
    3: (-5.5611, -6.7443e-02, 7.5728e-02, -3.5351e-02, -1.9532e-02, 3.4141e-02, -1.9544e-02, 6.2785e-03, -1.2376e-03, 1.2141e-04),
    4: (-2.7832, -4.6555e-02, -5.7528e-02, 3.1983e-01, -5.7894e-01, 5.739e-01, -3.4587e-01, 1.2723e-01, -2.644e-02, 2.3885e-03),
    5: (-0.81166, -1.8108e-02, -8.1683e-02, 2.8334e-01, -4.9342e-01, 5.1821e-01, -3.4848e-01, 1.4814e-01, -3.6504e-02, 3.9957e-03),
    6: (-0.078777, -8.8744e-02, 1.7338e-01, -5.0302e-01, 9.2452e-01, -1.0406e+00, 7.2272e-01, -3.028e-01, 7.0056e-02, -6.8387e-03),
    7: (-3.8911, -4.6146e-02, -5.7171e-02, 2.0424e-01, -3.1634e-01, 2.9123e-01, -1.6832e-01, 5.976e-02, -1.1879e-02, 1.013e-03),
    8: (-2.4107, -3.0515e-02, 4.5863e-02, -1.0596e-01, 1.4675e-01, -1.2535e-01, 6.4697e-02, -1.9673e-02, 3.2443e-03, -2.2376e-04),
    9: (-97.405, -6.2546e-02, 1.0415e-01, -1.7802e-01, 1.9814e-01, -1.4468e-01, 6.7138e-02, -1.8971e-02, 2.9687e-03, -1.9699e-04),
    10: (-2.655, -1.06e-01, 7.4095e-02, -4.41e-02, 1.1197e-02, 5.7372e-03, -5.1426e-03, 1.5199e-03, -1.9785e-04, 8.8704e-06),
    11: (-41.529, -8.3767e-02, 1.1457e-01, -1.3981e-01, 1.13e-01, -5.7975e-02, 1.9479e-02, -4.2556e-03, 5.5183e-04, -3.1963e-05),
    12: (-33.018, -1.1258e-01, 2.0439e-01, -2.4438e-01, 1.9309e-01, -1.0213e-01, 3.4975e-02, -7.3611e-03, 8.5731e-04, -4.1927e-05),
    13: (-13.044, -1.5423e-01, 1.3222e-01, -1.0964e-01, 7.0053e-02, -3.1012e-02, 8.7597e-03, -1.4657e-03, 1.3057e-04, -4.7175e-06),
    14: (-3.445, -7.7976e-02, 1.0112e-01, -9.8037e-02, 5.9659e-02, -2.4622e-02, 6.5323e-03, -1.0431e-03, 9.0814e-05, -3.3117e-06),
    15: (-100.0, 9.4653e-02, -3.6085e-02, 1.1177e-03, 1.9916e-03, -7.4426e-04, 1.6955e-04, -2.4416e-05, 1.9159e-06, -6.1315e-08),
    16: (42.303, -8.6794e-02, -1.0452e-03, 1.2844e-02, -4.39e-03, 7.7612e-04, -8.4572e-05, 5.7994e-06, -2.3203e-07, 4.1465e-09),
    17: (-3.3038, -8.0138e-02, 1.9028e-02, -1.8242e-03, -1.5625e-04, 6.716e-05, -8.7707e-06, 6.0539e-07, -2.2077e-08, 3.3464e-10),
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

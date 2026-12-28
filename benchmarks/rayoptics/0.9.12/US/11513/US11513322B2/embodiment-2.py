"""US11513322B2/embodiment-2: wide-angle lens, 8 elements, 7.752 mm, f/1.98. RayOptics 0.9.12.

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
EPD = 7.752 / 1.98
HALF_FIELD = 45.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.445, None),  # 1: stop
    (3.428, 0.356, (1.545, 55.81)),
    (3.872, 0.381, None),
    (6.891, 0.23, (1.6701, 19.39)),
    (6.706, 0.05, None),  # 5
    (7.161, 0.947, (1.545, 55.81)),
    (-10.963, 0.112, None),
    (15.25, 0.292, (1.6701, 19.39)),
    (8.3, 1.027, None),
    (38.509, 0.283, (1.5661, 37.71)),  # 10
    (26.0, 0.471, None),
    (6.941, 0.586, (1.6153, 25.94)),
    (4.321, 0.552, None),
    (3.248, 0.942, (1.545, 55.81)),
    (14.782, 1.857, None),  # 15
    (-4.433, 0.737, (1.545, 55.81)),
    (13.951, 0.384, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.2683, 1.2154e-03, -2.4947e-03, 1.9177e-03, -1.8315e-03, 1.1813e-03, -4.9613e-04, 1.2441e-04, -1.6786e-05, 9.3171e-07),
    3: (-0.49275, -7.2535e-05, -6.7443e-03, 6.9722e-03, -6.1426e-03, 3.7733e-03, -1.5159e-03, 3.6873e-04, -4.8037e-05, 2.5063e-06),
    4: (9.7848, -7.4708e-03, -1.5456e-02, 6.961e-03, 2.1736e-03, -3.846e-03, 1.895e-03, -4.8579e-04, 6.671e-05, -3.9694e-06),
    5: (-15.97, 2.836e-02, -5.2138e-02, 3.5195e-02, -8.0556e-03, -3.0163e-03, 2.5281e-03, -7.0686e-04, 9.3402e-05, -4.9027e-06),
    6: (10.291, 2.5318e-02, -4.2959e-02, 2.7493e-02, -4.8061e-03, -3.9952e-03, 2.8008e-03, -7.7936e-04, 1.0596e-04, -5.8247e-06),
    7: (1.4422, -7.6772e-03, 6.4006e-04, -7.3525e-04, 1.2897e-03, -8.8798e-04, 3.1736e-04, -6.1782e-05, 6.058e-06, -2.2742e-07),
    8: (36.94, -2.0687e-03, -3.8897e-04, 3.8628e-04, 8.8184e-04, -9.1914e-04, 3.9634e-04, -8.9951e-05, 1.0468e-05, -4.9151e-07),
    9: (8.0241, 1.8246e-03, -1.5247e-03, 8.238e-04, 2.5453e-04, -4.466e-04, 2.0411e-04, -4.5773e-05, 5.0845e-06, -2.2118e-07),
    10: (62.196, 1.1229e-02, -1.9855e-02, 9.0645e-03, -2.2282e-03, 1.4552e-04, 7.0748e-05, -2.1571e-05, 2.5182e-06, -1.1183e-07),
    11: (90.0, 1.7653e-02, -2.2505e-02, 8.9404e-03, -2.034e-03, 1.8896e-04, 2.1415e-05, -7.969e-06, 8.4653e-07, -3.2127e-08),
    12: (-75.83, 9.5245e-03, -3.498e-03, 3.8059e-04, 2.9606e-05, -1.6549e-05, 1.5259e-06, 5.3069e-08, -1.5657e-08, 6.701e-10),
    13: (-29.141, -1.1408e-02, 5.1047e-03, -1.968e-03, 4.9926e-04, -8.5308e-05, 9.4193e-06, -6.4285e-07, 2.4653e-08, -4.059e-10),
    14: (-8.8314, -9.4085e-04, -2.8515e-04, 5.2925e-06, -7.1414e-06, 5.713e-07, 4.1091e-08, -7.6586e-09, 3.7084e-10, -5.8608e-12),
    15: (6.3383, -7.972e-04, -4.5031e-04, 1.0979e-04, -2.7795e-05, 3.6042e-06, -2.4949e-07, 9.6033e-09, -1.9541e-10, 1.6462e-12),
    16: (-0.618, -1.0607e-02, 1.185e-03, -4.7604e-05, 3.1976e-06, -2.9511e-07, 1.4775e-08, -3.6477e-10, 3.9729e-12, -1.135e-14),
    17: (3.5341, -7.5985e-03, 4.8607e-04, -2.2362e-05, 1.0827e-06, -6.3543e-08, 2.8011e-09, -7.6842e-11, 1.1796e-12, -7.7197e-15),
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

"""US11333853B2/embodiment-2: miniature camera lens, 6 elements, 4.101 mm, f/1.75. RayOptics
0.9.12.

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
EPD = 4.101 / 1.75
HALF_FIELD = 43.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.385, None),  # 1: stop
    (2.15, 0.476, (1.5467, 55.82)),
    (3.046, 0.488, None),
    (-2.086, 0.15, (1.6781, 19.39)),
    (-2.146, 0.065, None),  # 5
    (16.096, 0.357, (1.5467, 55.82)),
    (-1.982, 0.097, None),
    (-2.432, 0.266, (1.6516, 22.54)),
    (11.684, 0.312, None),
    (1.244, 0.355, (1.6464, 23.54)),  # 10
    (1.456, 1.127, None),
    (1.612, 0.744, (1.5467, 55.82)),
    (1.504, 0.88, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.164, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.31561, 1.0105e-01, -1.9155e-01, 2.6847e-01, -1.8621e-01, -8.6196e-03, 7.5907e-02, -3.6858e-03, -3.1882e-02, 1.1415e-02),
    3: (2.714, -4.1163e-02, 3.2779e-01, -6.4259e-01, 5.3537e-01, -2.6185e-01, 2.301e-01, -1.7802e-01, 8.9682e-03, 2.5741e-02),
    4: (-10.182, 5.7305e-03, 2.7452e-01, -6.292e-01, 8.1296e-01, -1.0055e+00, 1.004e+00, -5.7406e-01, 1.1906e-01, 9.6189e-03),
    5: (-24.588, 3.9992e-02, 1.0756e-01, -3.1588e-01, 7.0309e-01, -1.199e+00, 1.1794e+00, -6.4118e-01, 1.8156e-01, -2.1219e-02),
    6: (-75.473, -7.4136e-02, 1.9986e-02, 1.4047e-01, -6.7379e-01, 1.6979e+00, -2.1364e+00, 1.3597e+00, -4.097e-01, 4.2947e-02),
    7: (-16.125, -1.8501e-01, 2.7553e-01, -7.2818e-02, -3.4373e-01, 7.1607e-01, -7.168e-01, 3.9363e-01, -1.1479e-01, 1.4283e-02),
    8: (-44.819, 4.3715e-03, 2.0551e-01, -2.7149e-01, 2.1152e-01, -1.3135e-01, 5.9526e-02, -1.8747e-02, 3.8488e-03, -2.9224e-04),
    9: (27.687, -3.6259e-02, 3.2069e-02, 1.7494e-02, -4.4423e-02, 3.1274e-02, -1.513e-02, 5.0718e-03, -8.7458e-04, 5.2487e-05),
    10: (-8.6182, 4.9824e-02, -8.5778e-02, 8.788e-02, -6.1802e-02, 2.8125e-02, -8.0486e-03, 1.3848e-03, -1.2944e-04, 4.9793e-06),
    11: (-11.477, 3.674e-02, -5.1718e-02, 4.0978e-02, -2.2859e-02, 8.4284e-03, -1.9935e-03, 2.9005e-04, -2.3524e-05, 8.1033e-07),
    12: (-4.6976, -2.611e-02, 1.251e-03, -4.8801e-03, 2.5407e-03, -5.9482e-04, 8.6993e-05, -9.0185e-06, 2.814e-07, 2.4538e-08),
    13: (-0.92477, -1.0974e-01, 3.1255e-02, -9.8703e-03, 2.386e-03, -3.9947e-04, 4.5582e-05, -3.5022e-06, 1.6362e-07, -3.4868e-09),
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

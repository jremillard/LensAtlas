"""US12554099B2/embodiment-8: miniature camera lens, 11 elements, 7.02 mm, f/1.78. RayOptics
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
STOP = 5
EPD = 7.02 / 1.78
HALF_FIELD = 40.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.793, 1.196, (1.545, 56.1)),  # 1
    (25.785, 0.046, None),
    (8.329, 0.306, (1.686, 18.4)),
    (5.882, 0.273, None),
    (0.0, 0.235, None),  # 5: stop
    (-60.558, 0.28, (1.686, 18.4)),
    (78.628, 0.11, None),
    (17.187, 0.502, (1.544, 56)),
    (-21.53, 0.05, None),
    (-17.271, 0.28, (1.634, 23.8)),  # 10
    (77.235, 0.114, None),
    (-2123.931, 0.417, (1.544, 56)),
    (-24.288, 0.053, None),
    (-24.424, 0.5, (1.544, 56)),
    (-15.087, 0.26, None),  # 15
    (66.969, 0.43, (1.634, 23.8)),
    (16.415, 0.092, None),
    (4.92, 0.601, (1.562, 44.6)),
    (7.583, 0.47, None),
    (3.035, 0.641, (1.566, 37.4)),  # 20
    (4.296, 0.98, None),
    (-11.496, 0.7, (1.534, 56)),
    (5.948, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.286, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.92212, 1.6615e-03, -2.16e-05, 3.75e-04, -2.2506e-04, 6.2494e-05, -8.7108e-06, 4.6536e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-90.995, 3.1316e-02, -2.9646e-02, 1.4659e-02, -4.379e-03, 7.8512e-04, -7.8171e-05, 3.3634e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-3.6784, 3.4265e-02, -3.0907e-02, 1.2806e-02, -2.815e-03, 2.4602e-04, 1.9081e-05, -3.8861e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.44944, 1.286e-02, -1.4605e-02, 8.0781e-03, -3.9875e-03, 1.4224e-03, -2.782e-04, 2.1157e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-10.219, -5.6883e-03, -4.3722e-03, -2.0417e-03, 3.0328e-03, -1.2624e-03, 2.7269e-04, -2.8202e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (49.989, -2.0733e-03, -2.8409e-03, -9.0298e-03, 8.3547e-03, -2.858e-03, 4.6047e-04, -3.0418e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-51.967, 7.1452e-03, 2.1486e-03, -1.2466e-02, 7.9269e-03, -2.1946e-03, 2.8915e-04, -1.5129e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (59.893, 1.4738e-02, -1.1449e-02, 2.3087e-03, -6.2108e-04, 3.7998e-04, -9.8116e-05, 8.3132e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (6.7525, 2.079e-02, -2.8283e-02, 1.5194e-02, -4.3131e-03, 6.3955e-04, -4.2768e-05, 7.9962e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 1.6885e-02, -2.213e-02, 1.1436e-02, -3.0798e-03, 3.6858e-04, 3.0221e-06, -4.7569e-06, 3.1074e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 2.0669e-03, -6.647e-03, 3.982e-03, -2.2904e-03, 8.0434e-04, -1.4774e-04, 1.3502e-05, -4.8677e-07, 0.0, 0.0, 0.0, 0.0),
    13: (48.989, -6.2783e-03, 7.8198e-03, -5.6648e-03, 2.0945e-03, -4.2364e-04, 4.3915e-05, -1.8125e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (40.947, -3.4755e-03, 9.6576e-03, -9.0069e-03, 3.7278e-03, -7.8369e-04, 8.2145e-05, -3.4275e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.1833e-02, 8.2358e-03, -6.7565e-03, 2.773e-03, -8.0665e-04, 1.8328e-04, -2.8466e-05, 2.5076e-06, -9.2314e-08, 0.0, 0.0, 0.0),
    16: (0.0, -6.0914e-03, -6.3707e-03, 5.3398e-03, -2.4268e-03, 5.9296e-04, -8.0503e-05, 5.6358e-06, -1.5429e-07, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 1.7797e-02, -4.0771e-02, 2.4097e-02, -8.4076e-03, 1.8675e-03, -2.6871e-04, 2.4311e-05, -1.2559e-06, 2.8285e-08, 0.0, 0.0, 0.0),
    18: (-1.5851, 2.5276e-02, -2.6974e-02, 1.4328e-02, -5.4372e-03, 1.4684e-03, -2.7719e-04, 3.5158e-05, -2.8281e-06, 1.295e-07, -2.5565e-09, 0.0, 0.0),
    19: (0.0, -2.4924e-02, 2.6241e-02, -1.4068e-02, 4.4262e-03, -8.9706e-04, 1.1943e-04, -1.0374e-05, 5.661e-07, -1.7609e-08, 2.3797e-10, 0.0, 0.0),
    20: (-1.1008, -3.8234e-02, 8.5866e-03, -2.4474e-03, 4.874e-04, -7.7207e-05, 9.5964e-06, -8.0694e-07, 4.0918e-08, -1.114e-09, 1.2429e-11, 0.0, 0.0),
    21: (-1.1712, -7.6324e-03, -4.5702e-03, 1.9959e-03, -5.3377e-04, 9.6387e-05, -1.181e-05, 9.6711e-07, -5.1391e-08, 1.6802e-09, -3.0313e-11, 2.2715e-13, 0.0),
    22: (-2.5985, -3.3357e-03, -9.6107e-03, 3.1611e-03, -4.064e-04, 1.7996e-05, 1.2344e-06, -2.1261e-07, 1.2873e-08, -4.1619e-10, 7.1557e-12, -5.1644e-14, 0.0),
    23: (0.0, 2.9438e-03, -9.4829e-03, 2.8873e-03, -4.9885e-04, 5.6978e-05, -4.5098e-06, 2.5101e-07, -9.7868e-09, 2.6147e-10, -4.5555e-12, 4.6587e-14, -2.1197e-16),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 3,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

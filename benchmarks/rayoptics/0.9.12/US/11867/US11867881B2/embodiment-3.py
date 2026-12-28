"""US11867881B2/embodiment-3: miniature camera lens, 9 elements, 7.783 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.783 / 2
HALF_FIELD = 41.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.54, None),  # 1: stop
    (3.158, 0.389, (1.5444, 55.82)),
    (3.548, 0.256, None),
    (6.31, 0.748, (1.6449, 22.54)),
    (6.152, 0.075, None),  # 5
    (6.812, 0.379, (1.5444, 55.82)),
    (7.628, 0.1, None),
    (5.259, 0.8, (1.5444, 55.82)),
    (-16.034, 0.1, None),
    (21.923, 0.26, (1.6359, 23.82)),  # 10
    (7.365, 0.782, None),
    (80.916, 0.273, (1.6153, 25.94)),
    (83.27, 0.402, None),
    (12.218, 0.595, (1.661, 20.53)),
    (4.893, 0.385, None),  # 15
    (3.407, 1.451, (1.5661, 37.71)),
    (31.309, 1.423, None),
    (-4.925, 0.851, (1.5661, 37.71)),
    (11.626, 0.318, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.222, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.2087, -3.2458e-04, 8.3843e-04, -1.15e-03, 1.2273e-03, -7.9539e-04, 2.9263e-04, -6.3053e-05, 7.3724e-06, -3.69e-07),
    3: (-1.9303, -5.4843e-03, -3.0926e-03, 3.3186e-03, -2.7154e-03, 1.6499e-03, -6.5451e-04, 1.5436e-04, -1.9202e-05, 9.3432e-07),
    4: (7.4292, -9.8374e-03, -1.2124e-02, 1.0486e-02, -5.3078e-03, 1.6903e-03, -2.8428e-04, 3.3052e-06, 6.8019e-06, -7.8473e-07),
    5: (-13.618, 3.3547e-02, -6.7317e-02, 6.7505e-02, -4.0661e-02, 1.5809e-02, -4.0316e-03, 6.5848e-04, -6.3308e-05, 2.8002e-06),
    6: (9.6223, 3.1181e-02, -6.7541e-02, 6.3458e-02, -3.5731e-02, 1.2187e-02, -2.462e-03, 2.5841e-04, -7.9457e-06, -4.2294e-07),
    7: (-79.075, -5.6879e-03, 4.5445e-04, 6.719e-05, -2.1095e-05, -3.9796e-06, 1.0443e-07, 2.1091e-07, 3.403e-08, -1.1386e-08),
    8: (-38.521, -2.4887e-03, -4.2449e-04, -4.4767e-05, 1.7994e-05, 5.5111e-06, 8.7239e-07, 9.1254e-08, -3.8823e-09, -6.1352e-09),
    9: (24.914, -9.8813e-03, -1.1773e-03, 1.9509e-03, -1.2238e-03, 4.8514e-04, -1.3208e-04, 2.4856e-05, -2.7404e-06, 1.3334e-07),
    10: (-13.234, -3.6484e-03, -3.0811e-03, 3.4663e-03, -1.7031e-03, 4.5718e-04, -5.8546e-05, 4.9969e-07, 7.2455e-07, -6.2674e-08),
    11: (7.7621, 4.5805e-04, -2.8459e-03, 2.1111e-03, -8.5219e-04, 1.359e-04, 1.3715e-05, -8.9038e-06, 1.3101e-06, -6.9541e-08),
    12: (462.3, 1.1245e-02, -1.6784e-02, 5.5805e-03, -1.9992e-05, -7.3922e-04, 2.9806e-04, -5.782e-05, 5.7946e-06, -2.3847e-07),
    13: (601.96, 2.0876e-02, -2.1835e-02, 7.7715e-03, -1.3169e-03, -8.3287e-05, 8.6578e-05, -1.748e-05, 1.6195e-06, -5.8267e-08),
    14: (-360.88, 8.8076e-03, -3.855e-03, 7.484e-04, -1.1476e-04, 1.7103e-05, -3.4232e-06, 5.0495e-07, -3.8508e-08, 1.1527e-09),
    15: (-50.542, -1.258e-02, 5.0359e-03, -1.9168e-03, 4.8661e-04, -8.2715e-05, 9.0306e-06, -6.0437e-07, 2.2471e-08, -3.5119e-10),
    16: (-13.538, -2.5979e-03, 9.2939e-05, -1.4745e-04, 2.3617e-05, -2.6652e-06, 2.0084e-07, -7.8662e-09, 9.6167e-11, 1.7433e-12),
    17: (-336.04, -1.3072e-05, -3.1833e-05, -4.6486e-05, 4.652e-06, -7.458e-08, -9.1665e-09, 4.9808e-10, -8.9268e-12, 4.7607e-14),
    18: (-0.65147, -1.0692e-02, 1.392e-03, -9.8332e-05, 9.3552e-06, -7.5779e-07, 3.6766e-08, -1.0113e-09, 1.4848e-11, -9.2248e-14),
    19: (2.2541, -7.0235e-03, 2.5715e-04, 1.1834e-05, -2.139e-06, 1.2865e-07, -4.466e-09, 9.2653e-11, -1.0438e-12, 4.8184e-15),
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

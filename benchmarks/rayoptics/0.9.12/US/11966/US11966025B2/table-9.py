"""US11966025B2/table-9: miniature camera lens, 9 elements, 3.869 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.869 / 1.9
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.254, None),  # 1: stop
    (1.909, 0.202, (1.544, 55.9)),
    (1.27, 0.03, None),
    (1.395, 0.493, (1.544, 55.9)),
    (21.512, 0.08, None),  # 5
    (3.174, 0.304, (1.639, 23.5)),
    (1.722, 0.123, None),
    (4.242, 0.471, (1.544, 55.9)),
    (-28.773, 0.137, None),
    (-11.018, 0.215, (1.544, 55.9)),  # 10
    (-10.965, 0.255, None),
    (-70.374, 0.29, (1.544, 55.9)),
    (-11.312, 0.078, None),
    (-2.957, 0.178, (1.639, 23.5)),
    (-3.874, 0.071, None),  # 15
    (2.169, 0.656, (1.544, 55.9)),
    (3.787, 0.405, None),
    (4.854, 0.414, (1.535, 55.7)),
    (1.546, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.89192, -3.3076e-02, -5.7148e-03, 5.8203e-02, -6.4426e-02, 4.0032e-02, -1.3731e-02, 1.6965e-03),
    3: (-1.3744, -8.5318e-02, -8.9234e-03, 8.893e-03, 8.063e-03, 1.3673e-02, 1.1602e-02, -1.9193e-02),
    4: (-0.62759, -5.4169e-02, -2.0904e-02, 3.9442e-03, 1.0916e-02, 8.26e-03, 2.3372e-03, -3.0459e-03),
    5: (400.46, -1.2422e-01, 3.658e-01, -5.0962e-01, 3.6704e-01, -1.5289e-01, 3.1925e-02, 1.3371e-02),
    6: (-36.778, -1.7382e-01, 3.7555e-01, -5.2767e-01, 3.7335e-01, -1.4328e-01, 3.5755e-02, 7.1917e-04),
    7: (-14.494, 8.364e-02, -2.4447e-01, 4.655e-01, -5.5035e-01, 3.2722e-01, -5.8093e-02, -8.2302e-03),
    8: (-7.5343, -1.0485e-02, -2.5286e-02, 3.2193e-02, -2.9217e-02, 2.9511e-02, -6.0871e-03, -5.9858e-04),
    9: (384.19, 1.2967e-02, -4.2387e-02, 8.133e-03, 3.586e-03, 3.8206e-03, -1.3008e-03, -3.6133e-03),
    10: (86.347, -3.3779e-02, 3.6413e-02, -1.5615e-02, -3.6827e-03, -9.6614e-04, -1.9589e-03, -9.7405e-04),
    11: (70.174, -5.5648e-02, 6.5138e-03, 1.8712e-02, -1.0831e-02, -4.678e-03, 7.7195e-05, 1.5011e-03),
    12: (-95506.0, -1.6982e-02, -5.722e-02, -2.6235e-02, 4.541e-03, 1.0991e-03, 1.4283e-03, 1.5313e-03),
    13: (69.417, -1.0924e-01, 1.0618e-01, -1.3148e-01, -1.249e-01, 3.1111e-01, -2.036e-01, 4.5909e-02),
    14: (1.6651, -3.8758e-02, 2.2197e-01, -4.2509e-01, 3.9971e-01, -1.7434e-01, 2.4196e-02, 1.4356e-03),
    15: (-29.231, -1.496e-01, 2.5815e-01, -3.0956e-01, 2.1575e-01, -7.9902e-02, 1.2198e-02, -1.0132e-04),
    16: (-15.468, -5.8015e-02, 5.8168e-02, -9.8754e-02, 5.2217e-02, -1.5611e-02, 2.8853e-03, -1.8854e-04),
    17: (-27.433, -1.4223e-02, 1.6786e-02, -2.6261e-02, 1.092e-02, -1.7466e-03, 8.7404e-05, 1.565e-06),
    18: (2.3, -3.3768e-01, 1.8428e-01, -5.864e-02, 1.3522e-02, -2.2552e-03, 2.359e-04, -1.143e-05),
    19: (-2.9944, -2.3445e-01, 1.5595e-01, -7.4024e-02, 2.2845e-02, -4.1894e-03, 4.1039e-04, -1.6505e-05),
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

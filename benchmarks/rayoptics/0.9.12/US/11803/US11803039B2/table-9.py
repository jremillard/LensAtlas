"""US11803039B2/table-9: wide-angle lens, 6 elements, 2.255 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.255 / 2.04
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -2.302, None),  # 1: stop
    (-3.458, 0.25, (1.5346, 55.69)),
    (18.937, 1.488, None),
    (1.815, 0.25, (1.6153, 25.94)),
    (3.053, 0.391, None),  # 5
    (4.473, 0.521, (1.5267, 76.6)),
    (-3.336, 0.373, None),
    (21.374, 0.25, (1.67, 19.39)),
    (3.254, 0.154, None),
    (7.005, 0.934, (1.5444, 55.82)),  # 10
    (-1.851, 0.273, None),
    (1.523, 0.509, (1.5876, 29.04)),
    (0.846, 0.738, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.199, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-36.322, 1.7116e-01, -1.0359e-01, 5.0512e-02, -1.7689e-02, 4.2699e-03, -6.9237e-04, 7.1994e-05, -4.328e-06, 1.1394e-07),
    3: (55.82, 2.8683e-01, -1.8132e-01, 1.302e-01, -7.9526e-02, 4.01e-02, -1.5371e-02, 3.7569e-03, -5.004e-04, 2.7512e-05),
    4: (-27.905, 4.975e-01, -1.5723e+00, 3.7025e+00, -6.795e+00, 7.9964e+00, -5.7712e+00, 2.5099e+00, -6.1005e-01, 6.3978e-02),
    5: (-6.0002, 3.5197e-02, -2.0097e-01, 8.2281e-01, -3.7414e+00, 9.2523e+00, -1.3521e+01, 1.2226e+01, -6.377e+00, 1.487e+00),
    6: (0.0, 1.094e-02, 9.3027e-02, -7.8873e-01, 3.2955e+00, -7.7018e+00, 1.0338e+01, -7.7477e+00, 2.9938e+00, -4.6452e-01),
    7: (-11.73, -1.4226e-01, 3.2163e-01, -1.9518e+00, 7.5958e+00, -1.909e+01, 3.0386e+01, -2.9475e+01, 1.5829e+01, -3.5696e+00),
    8: (0.0, -4.0686e-01, 6.572e-01, -1.2997e+00, 1.3634e+00, 1.3182e-01, -2.9167e+00, 4.3147e+00, -2.8384e+00, 7.3047e-01),
    9: (-83.628, -1.7435e-01, 3.7647e-02, 2.8354e-01, -6.3873e-01, 7.3451e-01, -5.1155e-01, 2.1728e-01, -5.2047e-02, 5.4198e-03),
    10: (-93.936, -1.0271e-01, -2.6167e-02, 1.118e-01, -3.9524e-02, -4.5524e-02, 5.0879e-02, -2.1701e-02, 4.3826e-03, -3.4272e-04),
    11: (-3.69, -2.1468e-01, 2.2338e-01, -1.6724e-01, 4.7907e-02, 3.6656e-02, -3.5288e-02, 1.1886e-02, -1.8561e-03, 1.1292e-04),
    12: (-7.8052, -4.0131e-01, 2.7746e-01, -1.1539e-01, 3.1155e-02, -5.4511e-03, 6.0331e-04, -3.9702e-05, 1.343e-06, -1.5399e-08),
    13: (-4.4537, -1.7147e-01, 9.436e-02, -3.2507e-02, 7.2111e-03, -1.0509e-03, 9.874e-05, -5.6996e-06, 1.8318e-07, -2.5074e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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

"""US9678314B2/embodiment-1: six-element phone lens. RayOptics 0.9.12."""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 40.25
EPD = 3.362 / 2.0

L1 = L4 = (1.5441, 56.12)
L2 = L3 = (1.6510, 21.51)
L5 = L6 = (1.5352, 56.12)
FILTER = (1.5168, 64.17)

ROWS = [  # radius (0 is flat), thickness, glass, then k and A4 to A16
    (0.0, -0.300, None),
    (1.28504, 0.512, L1, -2.9068e-01, 1.7847e-02, 3.5337e-02, -3.2663e-02, 9.4685e-04, 5.4841e-02, 6.4451e-02, -1.5483e-01),
    (18.14742, 0.030, None, 0.0, 2.3349e-02, -4.8761e-03, 5.6790e-02, 3.6658e-03, -1.0053e-01, -1.6407e-01, 2.7579e-02),
    (5.92272, 0.181, L2, 2.4765e+01, -1.7853e-02, 6.1522e-02, 4.9823e-02, -6.6393e-02, 2.4507e-02, 2.5579e-02, -3.2603e-01),
    (2.17454, 0.326, None, 7.1042e-02, 1.5093e-02, 2.4680e-02, 1.3370e-01, 8.4530e-02, -1.5029e-01, -2.0686e-01, 1.1062e+00),
    (-3.82949, 0.182, L3, 1.7812e+01, -1.8692e-02, -1.2079e-01, -3.7673e-02, 1.2424e-01, 2.6983e-01, 3.0893e-01, 8.1671e-01),
    (-4.76347, 0.036, None, 2.4346e+01, -5.4790e-03, -9.2846e-02, 6.7692e-03, 1.2583e-01, 1.6635e-01, 1.3185e-01, 8.3821e-02),
    (7.25357, 0.293, L4, 0.0, -1.3764e-01, 3.0334e-02, 2.4634e-02, 1.2091e-02, 2.0163e-02, 2.0732e-02, -4.4362e-02),
    (15.80279, 0.375, None, 0.0, -1.2637e-01, -7.4958e-03, 1.4838e-02, 9.3693e-03, 8.2769e-03, 2.9685e-03, -5.6950e-03),
    (-4.08575, 0.418, L5, 6.7607e+00, -5.2487e-02, -2.8816e-02, 5.5634e-03, -1.9302e-02, -2.6709e-03, 4.4631e-03, 4.6781e-03),
    (-1.04127, 0.400, None, -3.4085e+00, -8.3421e-02, 4.7625e-02, -2.5576e-03, 1.9143e-04, -1.2632e-03, -2.5269e-04, 2.4724e-04),
    (-2.23728, 0.266, L6, -1.4203e-01, -5.1284e-04, 1.1539e-02, 3.5187e-04, -1.8271e-04, -2.0026e-05, 3.6214e-07, 9.4893e-07),
    (2.07929, 0.400, None, -2.3334e+01, -5.9952e-02, 1.3586e-02, -3.3725e-03, 2.3140e-04, 1.3517e-05, 7.4264e-07, 1.3430e-07),
    (0.0, 0.210, FILTER),
    (0.0, 0.313, None),
]  # fmt: skip


def build(rows, epd, angles):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(angles), flds=list(angles))
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


FRACTIONS = (0.01, 0.4, 0.6, 1.0)
lens = build(ROWS, EPD, [HALF_FIELD * f for f in FRACTIONS])
heights = {}
for fraction, fld in zip(FRACTIONS, lens["optical_spec"]["fov"].fields):
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    heights[fraction] = abs(float(ray[-1][0][1]))


def distortion(fraction, small=FRACTIONS[0]):
    """Against the height of a chief ray at a very small angle, scaled by the tangent."""
    scale = heights[small] / math.tan(math.radians(small * HALF_FIELD))
    return 100 * (heights[fraction] / scale / math.tan(math.radians(fraction * HALF_FIELD)) - 1)


out = {"f": focal_length(lens)}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    out[f"f{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, [0.0, 1.0]))
out["ih"] = heights[1.0]
out["dist10"] = distortion(1.0)
out["dist06"] = distortion(0.6)
out["dist04"] = distortion(0.4)
print(json.dumps(out))

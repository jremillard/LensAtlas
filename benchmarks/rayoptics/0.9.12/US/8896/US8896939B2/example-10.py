"""Miniature camera lens, 4 elements, 1.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.01104977, -0.0078779149, -0.00033126003, 8.3024304e-05, 3.221939e-05, 6.7152372e-06, 5.3021057e-07, -1.67073e-07, -9.6242708e-08, -3.2695109e-08, -7.0827766e-09, -7.8723549e-10, 3.1926222e-10, 2.7850832e-10, 1.3678554e-10, 4.2913953e-11, 2.6549557e-12, -7.466595e-12),
    4: (-1.0, 0.07403255, -0.032325454, 0.01271098, 0.0098608357, 0.00092729186, -0.0012097047, -0.00093037853, -0.00049435722, -0.00019540421, -2.9930404e-05, 5.1252985e-05, -6.135039e-06, -2.6281426e-06, -6.7187873e-07, 5.9129031e-08, 2.6842531e-07, 2.6392422e-07, 2.1576211e-07),
    5: (-1.0, -0.024921375, 0.065979357, -0.015877328, -0.00025286593, 0.0036709338, 0.0015011329, -2.2996127e-05, -0.00030145792, -0.00016943331, -3.7640183e-05, 5.5710989e-05, 9.5788285e-07, -1.642981e-06, -2.4802545e-06, -1.9447676e-06, -1.2247259e-06, -2.715463e-07, 4.2258858e-07),
    6: (-1.0, 0.040337978, -0.054011336, 0.059186158, 0.1072726, -0.0018515481, -0.10137488, -0.056986103, -0.058655217, -0.020917184, 0.016062322, 0.13200323, 0.14549135, 0.031627017, -0.069400047, 0.16921584, -0.21987059, -0.96024239, 0.88070586),
    8: (-1.0, -0.038366826, -0.068175441, -0.26868762, 1.1783688, -0.93797061, -1.1776636, -0.13899522, 2.7508992, 2.657486, -2.418703, -4.4845308, -2.1773579, 1.4877129, 3.7827381, 8.2390345, 0.24455762, -19.020265, 10.361449),
    9: (-1.0, -0.076410674, 0.093410259, -0.075123881, -0.014023581, 0.02050249, 0.0092210629, -0.0023027895, -0.0048370712, -0.0030917945, -0.00065442043, 0.00035812212, 0.00055149146, 0.00042539773, 0.00020124978, 3.7908012e-05, -2.597557e-05, -4.5639461e-05, 1.1767671e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.1761, 1.3764, 1.7725),  # 1
    (4.377, 2.2372, None),
    (7.5697, 1.05, 1.53391),
    (1.0232, 0.8481, None),
    (2.0185, 2.2, 1.65181),  # 5
    (1000.0, 0.22, None),
    (0.0, 0.3094, None),
    (-1000.0, 1.7047, 1.53391),
    (-1.1342, 1.8, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.0964, None),  # 11
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))

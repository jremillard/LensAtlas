"""Miniature camera lens, 7 elements, 6.2 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0008, -0.0026159, -0.0006953, -0.00023187, -0.00022915, 0.00033723, -0.00034999, 0.00018051, -5.1493e-05, 5.8348e-06),
    3: (-1.9088, -0.02389, 0.049042, -0.058276, 0.059851, -0.04616, 0.023832, -0.0076565, 0.0013806, -0.00010658),
    4: (99.0, -0.040477, 0.061866, -0.098784, 0.13493, -0.12161, 0.069097, -0.023885, 0.0045815, -0.00037436),
    5: (0.0315, -0.1706, 0.23569, -0.58818, 1.0214, -1.0769, 0.6965, -0.27018, 0.057434, -0.0051171),
    6: (-0.0347, -0.1805, 0.21052, -0.51232, 0.862, -0.78545, 0.34167, -0.021964, -0.032563, 0.0080134),
    7: (-0.7328, -0.0078123, 0.03226, -0.093854, 0.4744, -1.0184, 1.4165, -1.2751, 0.65481, -0.14142),
    8: (-3.1902, -0.024183, 0.071601, -0.055569, 0.22797, -0.44252, 0.5345, -0.42905, 0.20695, -0.043306),
    9: (-0.3256, -0.038777, 0.088985, -0.1703, 0.55751, -1.1674, 1.5221, -1.2111, 0.53309, -0.097024),
    10: (82.2948, -0.095236, -0.037567, 0.26361, -1.1259, 2.6801, -3.8931, 3.3957, -1.6441, 0.33938),
    11: (5.7881, -0.096113, 0.022482, 0.011893, -0.14847, 0.33791, -0.40825, 0.28255, -0.1067, 0.017209),
    12: (-80.3673, -0.087043, -0.049224, 0.057435, -0.046752, 0.015624, 0.0073871, -0.0076879, 0.0022708, -0.00023187),
    13: (-78.8917, -0.11998, 0.016528, -0.0048506, -0.00042562, -0.0013417, 0.0038527, -0.0021159, 0.00045743, -3.5616e-05),
    14: (3.1371, -0.2132, 0.21494, -0.14829, 0.076459, -0.028858, 0.0077676, -0.0013991, 0.00014927, -7.0615e-06),
    15: (46.4556, -0.184, 0.15162, -0.096908, 0.047242, -0.017196, 0.0043452, -0.00070522, 6.5598e-05, -2.6393e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7495, None),  # 1
    (1.8974, 1.2364, 1.55),
    (-11.6943, 0.0304, None),
    (39.6279, 0.24, 1.67),
    (2.4464, 0.0348, None),  # 5
    (1.9823, 0.272, 1.65),
    (2.4417, 0.2993, None),
    (7.0497, 0.24, 1.55),
    (3.4685, 0.5669, None),
    (-11.7373, 0.4011, 1.67),  # 10
    (-6.614, 0.6758, None),
    (4.1147, 0.2707, 1.55),
    (3.9404, 0.4404, None),
    (-5.808, 0.5629, 1.54),
    (19.5854, 0.3924, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2985, None),  # 17
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

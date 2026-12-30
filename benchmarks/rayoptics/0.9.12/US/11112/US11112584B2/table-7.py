"""Miniature camera lens, 6 elements, 7.48 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0041, -0.00062596, -0.010764, 0.02372, -0.034946, 0.031012, -0.016982, 0.0054696, -0.00092649, 5.9226e-05),
    2: (99.0, -0.0057804, 0.0083091, -0.020865, 0.035473, -0.036487, 0.023053, -0.0087845, 0.0018621, -0.00017128),
    4: (-99.0, -0.0047463, -0.014221, 0.11807, -0.31757, 0.54741, -0.60551, 0.41383, -0.15961, 0.026626),
    5: (-1.502, 0.020735, 0.035338, -0.053468, -0.17804, 1.6608, -4.7062, 6.6797, -4.81, 1.3964),
    6: (0.98, -0.01228, -0.0017809, 0.37222, -1.6061, 3.9965, -6.148, 5.7842, -3.0433, 0.68118),
    7: (0.94, -0.063233, 0.12316, -0.17384, 0.34595, -0.49387, 0.32631, 0.10231, -0.24497, 0.085683),
    8: (55.5159, -0.15923, 0.057838, 0.28709, -0.87229, 1.4651, -1.6366, 1.0529, -0.29424, 0.0044968),
    9: (99.0, -0.11188, 0.13208, -0.076361, 0.11764, -0.19515, 0.15243, -0.053394, 0.0048553, 0.00090347),
    10: (-99.0, -0.036352, -0.021184, 0.06165, -0.047187, 0.020454, -0.0056407, 0.00097835, -9.7114e-05, 4.1981e-06),
    11: (-0.703, -0.00075094, -0.063111, 0.061268, -0.028978, 0.0092727, -0.0021796, 0.00035139, -3.3361e-05, 1.3739e-06),
    12: (-31.6648, -0.0051397, -0.014491, -0.0070252, 0.012588, -0.0060203, 0.0015212, -0.00022076, 1.7337e-05, -5.7033e-07),
    13: (99.0, -0.014868, 0.028788, -0.036965, 0.021226, -0.0070568, 0.0014395, -0.00017626, 1.1848e-05, -3.3598e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.87, 0.9432, 1.55),  # 1
    (111.2973, 0.4214, None),
    (0.0, 0.05, None),
    (-12.0725, 0.4, 1.67),
    (4.1914, 0.174, None),  # 5
    (2.9148, 0.3, 1.55),
    (2.7341, 0.4041, None),
    (-8.5784, 0.3, 1.55),
    (-17.6498, 0.945, None),
    (-94.4181, 0.7697, 1.67),  # 10
    (-6.2396, 0.0552, None),
    (-4.8979, 0.35, 1.54),
    (156.5831, 1.3492, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2181, None),  # 15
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

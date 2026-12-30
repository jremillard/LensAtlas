"""Miniature camera lens, 7 elements, 5.17 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.3105, -0.02058, -0.011523, 0.005535, 0.0015425, -0.004913, 0.0034311, -0.0011596, 0.00019826, -1.3781e-05),
    3: (-0.79, -0.034565, -0.024297, 0.017492, -0.0064382, 0.0003182, 0.0011392, -0.00057645, 0.00011934, -9.351e-06),
    4: (0.2612, -0.0068168, -0.014344, 0.0050663, 0.00053746, -0.0016784, 0.001189, -0.00044904, 8.5373e-05, -6.4351e-06),
    5: (47.7738, -0.006093, 0.019669, -0.033349, 0.027365, -0.014307, 0.0049583, -0.0011041, 0.00014281, -8.1519e-06),
    6: (0.1093, -0.066545, 0.038148, -0.029907, 0.015627, -0.0040923, -0.00020777, 0.00047268, -0.00012268, 1.0756e-05),
    7: (0.007, -0.071687, 0.02736, -0.0094334, -0.0040817, 0.007571, -0.0048498, 0.0016731, -0.00030574, 2.3059e-05),
    8: (98.4454, -0.021241, 0.0089087, -0.019629, 0.022011, -0.015369, 0.0064365, -0.0015078, 0.00015802, -2.66e-06),
    9: (-0.0258, -0.035283, 0.0064414, 0.005196, -0.013132, 0.012165, -0.0062531, 0.0018666, -0.00030525, 2.1153e-05),
    10: (-0.9018, 0.0015049, 0.022814, -0.019146, 0.010893, -0.0038744, 0.00092673, -0.00014683, 1.3691e-05, -5.5971e-07),
    11: (-0.5506, -0.033983, 0.04157, -0.02729, 0.012625, -0.0039516, 0.00082241, -0.00010568, 7.4081e-06, -2.1406e-07),
    12: (-1.1675, -0.033705, 0.019015, -0.012206, 0.0045166, -0.0011573, 0.0002025, -2.2343e-05, 1.3795e-06, -3.609e-08),
    13: (-1.5396, -0.022924, 0.019923, -0.011107, 0.0032668, -0.00058455, 6.6794e-05, -4.7762e-06, 1.9342e-07, -3.3548e-09),
    14: (-1.0949, -0.15393, 0.0457, -0.010267, 0.0019201, -0.00027047, 2.6e-05, -1.5843e-06, 5.4761e-08, -8.1277e-10),
    15: (-1.0381, -0.14703, 0.04533, -0.011103, 0.0019763, -0.00024618, 2.0755e-05, -1.1142e-06, 3.3932e-08, -4.4212e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1384, None),  # 1
    (3.2848, 0.2817, 1.57),
    (3.1077, 0.2187, None),
    (3.0976, 0.8796, 1.55),
    (-16.2613, 0.0509, None),  # 5
    (2.9433, 0.3076, 1.68),
    (1.9752, 0.8368, None),
    (-18.8109, 0.7157, 1.55),
    (-3.8991, 0.4186, None),
    (-1.7505, 0.4348, 1.68),  # 10
    (-2.4045, 0.05, None),
    (2.4516, 0.5839, 1.55),
    (2.6596, 0.4297, None),
    (1.5429, 0.5662, 1.54),
    (1.3529, 0.4859, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.8401, None),  # 17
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

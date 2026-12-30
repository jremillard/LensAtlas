"""Miniature camera lens, 5 elements, 7.48 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.7414701, -0.03058408, 0.1973165, -0.4358094, 0.5821343, -0.4898534, 0.2628277, -0.08720495, 0.01630582, -0.001311051),
    3: (-43.42805, 0.04031844, 0.09749123, -0.6225348, 1.348525, -1.593631, 1.130695, -0.4817746, 0.1139147, -0.01150899),
    4: (25.72861, -0.02152945, 0.3894842, -2.245819, 5.961555, -8.961, 8.171327, -4.496654, 1.376601, -0.180369),
    5: (-6.595814, -0.2516725, 4.561841, -31.14181, 124.766, -310.1231, 487.2015, -470.6478, 255.1771, -59.41673),
    6: (-89.37349, 0.1643011, -0.2528672, -0.07871114, 4.079191, -14.33994, 25.02954, -24.56281, 12.94582, -2.860219),
    7: (14.32742, 0.2123609, -0.6408694, 2.611068, -6.255016, 8.779641, -6.77002, 1.901818, 0.7151153, -0.4349869),
    8: (-39.54546, -0.03437992, 0.0171068, -0.04741159, 0.07718685, -0.06003864, 0.02491713, -0.005570074, 0.0006185231, -2.565838e-05),
    9: (-0.02496859, -0.1728277, 0.3413265, -0.3678102, 0.2203565, -0.06685405, 0.00515555, 0.002507877, -0.0006859555, 5.188861e-05),
    10: (-4.209917, -0.3533435, 0.7657765, -0.8637425, 0.5749303, -0.237979, 0.06265711, -0.01035144, 0.0009959457, -4.334503e-05),
    11: (-3.44108, -0.1224566, 0.265222, -0.280902, 0.1785743, -0.07488244, 0.02109851, -0.003836735, 0.0004033499, -1.844833e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7869, None),  # 1
    (1.7655, 1.15, 1.544),
    (-12.8478, 0.202, None),
    (7.3961, 0.4534, 1.671),
    (1.9439, 0.4554, None),  # 5
    (-126.1565, 0.3033, 1.544),
    (4.292, 1.9528, None),
    (-5.1089, 0.5846, 1.671),
    (-2.9453, 0.0578, None),
    (-2.5166, 0.39, 1.544),  # 10
    (-3.9438, 0.1301, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.6108, None),  # 13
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

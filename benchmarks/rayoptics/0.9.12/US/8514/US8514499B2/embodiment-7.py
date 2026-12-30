"""Miniature camera lens, 6 elements, 5.63 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.259665, 8.43394e-05, -0.00658281, 0.0125885, -0.0166406, 0.0108772, -0.0037448),
    3: (-1.0, -0.0394344, 0.0437983, -0.0156098, -0.0255775, 0.0237757, -0.00808236),
    4: (-28.9526, -0.0970345, 0.133975, -0.0747482, -0.00357395, 0.0229013, -0.00852593),
    5: (-18.2997, -0.0286117, 0.085684, -0.0529805, 0.0142653, 0.00342273, -0.00127936),
    6: (-1.0, -0.079151, -0.00777148, 0.000239837, 0.00577263, -0.00667915, 0.00138065),
    7: (-1.0, -0.0443022, -0.0105731, 0.00267464, 0.00111472, -0.000441976, -8.71899e-05),
    8: (-1.60994, 0.141314, -0.186935, 0.122331, -0.0587355, 0.0167381, -0.00197537),
    9: (-0.445646, 0.0711645, -0.0602009, 0.0330779, -0.0151063, 0.00386235, -0.000329963),
    10: (-38.6538, -0.0843312, 0.0410163, -0.0141375, 0.00198904, -0.000145339, 6.48457e-06),
    11: (-9.9346, -0.0267922, 0.00153677, 0.00621595, -0.00327966, 0.000599908, -3.7435e-05),
    12: (-1.0, -0.0526529, 0.00951974, -0.000708344, 1.4338e-06, 3.11537e-06, -1.45544e-07),
    13: (-6.20846, -0.033379, 0.00613926, -0.000902229, 7.77887e-05, -3.50535e-06, 5.89261e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.315, None),  # 1
    (2.023364, 0.771, 1.53),
    (32.259952, 0.132, None),
    (9.449957, 0.25, 1.65),
    (3.537988, 0.556, None),  # 5
    (-6.448415, 0.582, 1.53),
    (-4.961605, 0.706, None),
    (-1.28773, 0.295, 1.65),
    (-1.769275, 0.07, None),
    (8.841707, 0.635, 1.53),  # 10
    (-2.144522, 0.473, None),
    (12.820513, 0.44, 1.53),
    (1.570346, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.722, None),  # 15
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

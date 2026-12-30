"""Miniature camera lens, 4 elements, 3 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-6.8251168, -0.1494892, 1.6830158, -3.983508, 2.1180103, 6.0512501, -6.745674, -10.696916, 10.629136),
    3: (0.0, -0.12897269, 0.91595373, -5.1197681, 11.771381, -13.998553, 4.806087, 2.666595, -2.0469411),
    4: (0.0, 0.00030632027, 0.67906827, 0.58990036, -3.3402935, 3.1466479, 14.477557, -36.139358, 23.302587),
    5: (0.0, -0.12071988, 1.6694891, -2.1712088, -0.041057908, 6.1149645, -2.6344287, -8.6875854, 6.5689483),
    6: (-11.000009, -0.16956326, 1.3130779, -3.9242623, 5.1528121, -1.5958174, -1.9787621, 1.6301664, -0.26341821),
    7: (8.6746117, -0.014561565, -0.0575919, -0.17545563, -0.041444629, 0.81493181, -0.64869533, -0.41678833, 0.78863187),
    8: (0.0, 0.56321635, -3.308594, 4.3763369, -2.4558146, -0.86899727, 0.362247, 1.4794709, -0.73157925),
    9: (-10.9999996, 0.13748001, -1.2478992, 1.2256274, -0.46142447, -0.0081108082, 0.025612777, 0.054715841, -0.028539137),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (1.122, 0.358, 1.536228),
    (29.037, 0.08, None),
    (-1.282, 0.3, 1.639891),
    (-2.468, 0.08, None),  # 5
    (3.303, 0.45, 1.536228),
    (-6.04, 1.004, None),
    (-1.73, 0.3, 1.536228),
    (2.524, 0.2, None),
    (0.0, 0.357, None),  # 10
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
print(json.dumps(out))

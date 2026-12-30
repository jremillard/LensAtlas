"""Miniature camera lens, 5 elements, 3.82 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 9.292e-05, 0.06615, -0.46876, 2.2736, -6.8969, 12.919, -14.547, 8.9832, -2.3594),
    2: (0.0, -0.1344, 0.0047047, 0.80047, -3.1549, 6.8291, -8.2702, 3.6967, 2.0481, -2.0223),
    3: (0.0, -0.13844, 0.32083, -0.59398, 4.5885, -22.225, 58.941, -88.684, 71.681, -24.176),
    4: (0.0, -0.010155, 0.34692, -1.2824, 9.3958, -44.661, 127.0, -211.57, 191.51, -72.14),
    5: (0.0, -0.22561, -0.38804, 3.5295, -22.534, 87.795, -215.89, 323.02, -268.89, 95.77),
    6: (0.0, -0.1878, 0.013349, -0.49723, 2.2851, -6.1579, 10.014, -9.6579, 5.08, -1.1024),
    7: (0.0, 0.021561, -0.11378, 0.15602, -0.18459, 0.1482, -0.083714, 0.032072, -0.0070283, 0.00064046),
    8: (-1.4917, 0.10805, -0.12151, 0.12601, -0.042221, -0.020802, 0.022542, -0.0079207, 0.0012982, -8.3679e-05),
    9: (0.0, -0.11511, -0.013559, 0.12819, -0.096389, 0.037414, -0.0087522, 0.0012485, -0.00010055, 3.5232e-06),
    10: (-1.0, -0.23965, 0.15691, -0.082566, 0.032736, -0.0093539, 0.001812, -0.00022375, 1.5977e-05, -5.0551e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3248, 0.6195, 1.55),  # 1
    (5.4349, 0.057, None),
    (43.4166, 0.23, 1.67),
    (4.8811, 0.3575, None),
    (-8.7569, 0.3978, 1.55),  # 5
    (-13.1005, 0.4435, None),
    (-39.9957, 0.4868, 1.55),
    (-1.6538, 0.5362, None),
    (-2.4206, 0.318, 1.54),
    (2.5104, 0.3147, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.389, None),  # 12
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

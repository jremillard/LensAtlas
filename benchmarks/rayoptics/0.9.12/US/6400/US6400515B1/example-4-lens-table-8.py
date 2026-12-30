"""Zoom lens, 13 elements, 6 to 34.6 mm, f/2.73 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d26
    1: (0.5, 15.126, 4.717, 0.4, 2.292407),
    2: (8.903, 6.723, 2.4, 2.717, 2.297281),
    3: (15.126, 0.5, 0.2, 4.917, 2.285727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00015037, -4.1303e-07, -6.7332e-09, 0.0),
    7: (0.0, 0.00011096, 2.5794e-06, 1.6455e-07, 0.0),
    14: (0.0, 3.0579e-05, 3.4943e-06, -4.1149e-07, 1.6505e-08),
    17: (0.0, -0.00046605, 4.2583e-07, -1.7528e-09, 0.0),
    18: (0.0, 0.00039333, 1.2845e-05, 6.5431e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (51.292, 0.8, 1.8335),  # 1
        (28.707, 3.874, 1.49411),
        (-88.318, 0.1, None),
        (19.533, 2.187, 1.74575),
        (38.766, d5, None),  # 5
        (76.536, 0.75, 1.7725),
        (7.248, 4.289, None),
        (-9.577, 0.7, 1.48749),
        (14.103, 1.327, 1.8335),
        (119.341, d10, None),  # 10
        (0.0, 0.5, None),
        (14.886, 1.645, 1.76163),
        (-54.79, 1.0, 1.84666),
        (47.323, d14, None),
        (7.049, 3.069, 1.6503),  # 15
        (-87.401, 1.297, None),
        (107.653, 1.0, 1.84666),
        (7.817, 1.736, None),
        (10.41, 2.338, 1.48749),
        (-16.932, d20, None),  # 20
        (117.244, 0.8, 1.7545),
        (6.4, 0.1, None),
        (6.592, 2.286, 1.64387),
        (45.168, 1.0, None),
        (0.0, 3.4, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

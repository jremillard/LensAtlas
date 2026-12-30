"""Zoom lens, 6 elements, 3.3 to 19.8 mm, f/4.1 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.174, 5.567, 1.5, 1.865532),
    2: (2.898, 1.804, 5.263, 1.87101),
    3: (10.969, 0.5, 6.567, 1.876658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 0.0043211, -0.0026499, 0.00085892, -0.00013129, 8.6344e-06),
    5: (0.0, -0.00999, -0.0029443, -0.00090977, 0.00039506, -7.1124e-05),
    9: (0.0, -0.0090209, 0.00041064, -0.0029246, 0.0013103, -0.00028195),
    11: (0.0, 0.0073187, 0.0021358, -0.00030599, -0.0012063, 0.00053304),
    12: (0.0, 0.028827, 0.010287, -0.00097538, -0.0016814, 0.0018718),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (11.31, 0.6, 1.84666),  # 1
        (7.193, 3.5, 1.58267),
        (-275.037, d3, None),
        (-12.399, 0.5, 1.8042),
        (2.023, 1.0, None),  # 5
        (4.407, 1.2, 1.7985),
        (13.816, d7, None),
        (0.0, 0.4, None),
        (1.987, 1.34, 1.48749),
        (-7.04, 0.13, None),  # 10
        (47.462, 0.8, 1.84666),
        (5.237, d12, None),
        (0.0, 4.0, 1.5168),
        (0.0, d14, None),  # 14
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

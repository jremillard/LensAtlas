"""Zoom lens, 8 elements, 2.5 to 7.42 mm, f/1.33 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d16, d18
    1: (26.1, 7.84, 0.76, 2.77, 1.26799),
    2: (9.09, 5.35, 0.97, 5.06, 1.25742),
    3: (3.28, 1.7, 1.41, 8.27, 1.26483),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.98534, -0.000144234, -2.9776e-07, -9.3598e-09),
}  # fmt: skip


def rows(d6, d7, d11, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (30.105, 1.4, 1.883),  # 1
        (9.304, 8.25, None),
        (-33.876, 0.87, 1.6968),
        (17.481, 1.02, None),
        (18.552, 2.19, 1.95906),  # 5
        (45.536, d6, None),
        (0.0, d7, None),
        (21.416, 2.4, 1.6935),
        (103.258, 0.4, None),
        (15.438, 3.8, 1.59282),  # 10
        (-21.319, d11, None),
        (17.344, 2.78, 1.883),
        (-15.471, 0.7, 1.76182),
        (6.519, 2.78, None),
        (11.304, 2.2, 1.59282),  # 15
        (-44.287, d16, None),
        (0.0, 2.0, 1.52),
        (0.0, d18, None),  # 18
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

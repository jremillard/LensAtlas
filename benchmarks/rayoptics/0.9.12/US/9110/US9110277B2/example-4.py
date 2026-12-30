"""Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d6, d8, d16
    1: (7.62, 10.29, 14.78, 1.0),
    2: (6.69, 6.09, 16.32, 4.33),
    3: (6.85, 1.5, 17.05, 8.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -9.949e-07, 0.0, 0.0, 0.0),
    4: (0.0, -5.7861e-05, -1.4664e-07, 4.4497e-10, -2.937e-12),
    5: (0.0, -1.2189e-05, -6.5361e-09, 0.0, 0.0),
    10: (0.0, -4.7803e-05, -1.2278e-07, 2.3968e-10, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (66.661, 1.5, 1.51633),  # 1
        (15.71, d2, None),
        (63.354, 2.0, 1.53116),
        (16.412, 10.92, None),
        (26.397, 3.6, 1.60737),  # 5
        (75.599, d6, None),
        (33.612, 5.5, 1.51633),
        (-69.522, d8, None),
        (0.0, 5.58, None),
        (-25.036, 4.15, 1.58913),  # 10
        (-16.786, 1.2, 1.84666),
        (306.451, 3.63, None),
        (-185.652, 5.6, 1.65844),
        (-20.366, 2.1, None),
        (-68.197, 3.4, 1.51633),  # 15
        (-29.072, d16, None),
        (32.196, 5.0, 1.51633),
        (-236.95, 6.0, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 20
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

"""Zoom lens, 10 elements, 28.9 to 86.89 mm, f/3.98 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19, d20
    1: (35.7, 1.68, 15.37, 0.0, 38.90049),
    2: (13.01, 8.12, 8.93, 12.75, 38.9176),
    3: (0.99, 14.99, 2.05, 36.95, 38.93743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.94921e-05, 1.603327e-08, 3.08711e-10, -2.21116e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.859, 1.8, 1.622992),  # 1
        (18.85, 8.98, None),
        (-81.993, 1.6, 1.603112),
        (55.71, 0.15, None),
        (29.393, 2.55, 1.84666),  # 5
        (47.573, d6, None),
        (56.647, 2.08, 1.701536),
        (-190.859, 0.1, None),
        (27.9, 1.0, 1.84666),
        (15.524, 4.72, 1.603112),  # 10
        (-129.021, d11, None),
        (0.0, 1.74, None),
        (-81.635, 0.8, 1.6727),
        (14.073, 2.61, 1.805181),
        (48.771, d15, None),  # 15
        (-139.337, 1.0, 1.58306),
        (264.589, 0.66, None),
        (-163.311, 2.45, 1.51633),
        (-27.55, d19, None),
        (0.0, d20, None),  # 20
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

"""Zoom lens, 8 elements, 6.45 to 30.88 mm, f/3.28 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d16
    1: (1.3, 14.73, 5.7, 1.44, 1.319617),
    2: (11.09, 3.95, 10.28, 2.56, 1.316614),
    3: (13.82, 1.45, 15.19, 1.44, 1.310942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.34186e-05, 0.0, 0.0, 0.0),
    5: (-3.49961, 0.00237, -6.03356e-05, 1.58479e-06, -1.64088e-08),
    8: (-2.26447, 0.000179021, 4.68002e-06, -1.03392e-06, 0.0),
    13: (0.0, 1.17574e-05, 1.75485e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (21.262, 0.8, 1.84666),  # 1
        (14.82, 3.2, 1.696797),
        (145.686, d3, None),
        (-57.748, 1.2, 1.86153),
        (5.324, 1.94, None),  # 5
        (9.241, 1.7, 1.92286),
        (20.001, d7, None),
        (6.895, 2.1, 1.51633),
        (-13.974, 0.3, None),
        (6.242, 1.5, 1.772499),  # 10
        (13.75, 1.1, 1.84666),
        (3.791, d12, None),
        (10.057, 1.9, 1.583126),
        (101.381, d14, None),
        (0.0, 1.3, 1.51633),  # 15
        (0.0, d16, None),  # 16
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

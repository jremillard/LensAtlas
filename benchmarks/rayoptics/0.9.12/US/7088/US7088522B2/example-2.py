"""Zoom lens, 11 elements, 6.18 to 71.6 mm, f/2.89 to 3.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d22, d24
    1: (0.8, 25.7, 8.2, 5.04, 2.3, 8.817276),
    2: (24.57, 7.32, 1.638, 4.08, 7.53, 8.820402),
    3: (32.4, 2.14, 1.395, 9.86, 1.35, 8.808353),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.118699, -9.45131e-05, 3.73897e-05, -9.38973e-05, 2.82019e-05, -3.80754e-06, 9.92306e-08, 0.0, 2.14516e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (61.7, 1.4, 1.84666),  # 1
        (33.739, 4.2, 1.48749),
        (-898.423, 0.2, None),
        (32.45, 3.0, 1.772499),
        (99.562, d5, None),  # 5
        (36.566, 0.9, 1.834),
        (7.869, 4.26, None),
        (-27.388, 0.65, 1.603112),
        (21.339, 0.8, None),
        (15.41, 2.0, 1.92286),  # 10
        (41.628, d11, None),
        (0.0, d12, None),
        (10.35, 2.7, 1.583126),
        (-145.235, 2.3, None),
        (13.635, 0.7, 1.84666),  # 15
        (8.331, 0.8, None),
        (34.335, 1.6, 1.48749),
        (127.356, 1.16, None),
        (0.0, d19, None),
        (22.014, 2.4, 1.696797),  # 20
        (-15.869, 0.6, 1.84666),
        (-44.811, d22, None),
        (0.0, 2.2, 1.51633),
        (0.0, d24, None),  # 24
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

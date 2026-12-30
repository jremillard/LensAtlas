"""Zoom lens, 11 elements, 2.85 to 9.81 mm, f/1.3 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7, d8, d20
    1: (19.09, 7.25, 0.5),
    2: (1.85, 2.88, 6.3),
    3: (0.5, 0.5, 9.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.000135805, 4.98236e-07, -1.54009e-08),
    10: (0.0, 0.000288682, 0.0, 0.0),
    20: (0.0, 0.000147907, 3.95693e-07, 2.48465e-07),
}  # fmt: skip


def rows(d7, d8, d20):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (18.488, 0.85, 1.83481),  # 1
        (8.95, 4.4, None),
        (-120.129, 0.8, 1.43875),
        (7.342, 4.0, None),
        (-15.684, 0.8, 1.43875),  # 5
        (9.559, 3.3, 1.6134),
        (-55.55, d7, None),
        (0.0, d8, None),
        (10.473, 3.7, 1.59522),
        (-15.594, 0.15, None),  # 10
        (-28.453, 0.8, 1.64),
        (13.162, 4.0, 1.59522),
        (-13.219, 0.3, None),
        (-36.745, 0.8, 1.834),
        (9.42, 0.32, None),  # 15
        (9.691, 3.0, 1.59522),
        (-16.403, 0.16, None),
        (37.265, 3.3, 1.59522),
        (-7.959, 0.8, 1.6134),
        (35.632, d20, None),  # 20
        (0.0, 2.78, 1.51633),
        (0.0, 3.4, None),
        (0.0, 0.5, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

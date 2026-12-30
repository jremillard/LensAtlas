"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d25
    1: (17.8289, 3.5982, 9.147, 38.600105),
    2: (6.3818, 8.1846, 4.5606, 45.152587),
    3: (1.5051, 11.7305, 1.0148, 50.218525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.78e-06, 4.468e-09, -7.609e-12, 1.215e-14),
}  # fmt: skip


def rows(d8, d13, d16, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (49.529, 2.5, 1.77279),  # 1
        (19.409, 13.0, None),
        (-82.454, 2.0, 1.78797),
        (38.992, 2.8, None),
        (153.969, 4.0, 1.75692),  # 5
        (-153.969, 0.2, None),
        (34.815, 3.5, 1.75692),
        (51.692, d8, None),
        (43.02, 1.2, 1.71736),
        (22.359, 5.5, 1.5186),  # 10
        (-56.755, 3.3045, None),
        (48.361, 3.0, 1.713),
        (436.187, d13, None),
        (-63.76, 1.2, 1.7481),
        (22.25, 4.0, 1.80518),  # 15
        (76.693, d16, None),
        (28.759, 3.0, 1.65844),
        (68.431, 1.5, None),
        (67.908, 2.0, 1.7847),
        (27.642, 2.5, None),  # 20
        (2058.323, 4.0, 1.79668),
        (-50.144, 0.2, None),
        (105.997, 8.0, 1.6228),
        (-20.35, 1.7, 1.86074),
        (-44.631, d25, None),  # 25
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

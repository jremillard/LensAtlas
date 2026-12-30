"""Zoom lens, 11 elements, 29.1 to 131 mm, f/4.15 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (23.6741, 34.75, 2.3259, 6.5774, 38.387109),
    2: (18.3305, 8.8868, 4.0848, 4.6767, 69.755458),
    3: (12.2908, 1.0, 6.3544, 1.8645, 109.994571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 6.0788e-07, -1.372e-09, -2.4116e-12, 4.6638e-16, 0.0),
    3: (0.0, 1.332e-06, 6.667e-09, -4.8886e-12, 5.3241e-15, 0.0),
    18: (0.0, 2.9838e-05, 1.8633e-07, -2.9434e-09, 4.456e-11, -1.9302e-13),
}  # fmt: skip


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (36.3638, 7.0, 1.84666),  # 1
        (53.8382, 0.5, None),
        (58.2565, 1.7, 1.7725),
        (20.5135, d4, None),
        (-60.9835, 4.7, 1.6727),  # 5
        (-27.4245, 1.35, 1.788),
        (-245.7954, d7, None),
        (37.416, 1.0, 1.84666),
        (18.4006, 4.7, 1.72916),
        (400.7791, 0.15, None),  # 10
        (21.2191, 6.9, 1.497),
        (-163.1616, d12, None),
        (0.0, 1.0, None),
        (-119.5507, 3.25, 1.84666),
        (-14.7627, 1.2, 1.801),  # 15
        (40.9988, d16, None),
        (134.4054, 1.25, 1.7725),
        (212.6147, 0.15, None),
        (18.1971, 1.7, 1.48749),
        (21.4921, d20, None),  # 20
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

"""Zoom lens, 11 elements, 29 to 87 mm, f/3.5 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20
    1: (34.82, 5.07, 7.91, 36.68579),
    2: (11.65, 8.08, 5.32, 52.7389),
    3: (1.35, 11.7, 1.34, 73.307),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 3.0142e-06, -7.2479e-11, 8.7347e-12),
}  # fmt: skip


def rows(d8, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (62.862, 1.2, 1.60311),  # 1
        (20.959, 8.91, None),
        (218.908, 1.5, 1.6779),
        (36.179, 1.18, None),
        (34.154, 3.5, 1.84666),  # 5
        (69.896, 0.2, None),
        (61.265, 1.5, 1.58547),
        (46.22, d8, None),
        (25.294, 4.44, 1.58913),
        (-54.811, 0.1, None),  # 10
        (30.668, 4.64, 1.51742),
        (-28.088, 1.0, 1.80518),
        (175.833, d13, None),
        (-67.968, 4.05, 1.80518),
        (-14.0, 1.0, 1.8061),  # 15
        (42.304, d16, None),
        (-743.698, 3.37, 1.7725),
        (-20.01, 1.14, None),
        (-14.826, 1.0, 1.80518),
        (-23.413, d20, None),  # 20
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

"""Zoom lens, 10 elements, 5.13 to 49.41 mm, f/3.6 to 5.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21
    1: (0.8, 14.55, 5.15, 5.1),
    2: (2.59, 7.37, 6.25, 8.06),
    3: (7.93, 4.47, 7.38, 10.02),
    4: (21.91, 0.6, 15.13, 5.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, -6.14276e-08, 9.77866e-10),
    7: (-1.56696, 0.00144884, 1.52014e-05, -4.75276e-07, 0.0),
    13: (-4.57127, 0.000314925, -5.97405e-06, -9.88344e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.991, 1.1, 1.84666),  # 1
        (23.467, 3.05, 1.48749),
        (410.568, 0.2, None),
        (24.414, 2.35, 1.6968),
        (92.061, d5, None),  # 5
        (105.108, 1.0, 1.84862),
        (4.72, 2.8, None),
        (-17.005, 0.6, 1.713),
        (114.238, 0.2, None),
        (12.565, 1.3, 1.94595),  # 10
        (54.984, d11, None),
        (0.0, -0.2, None),
        (9.406, 1.65, 1.76753),
        (-28.447, 2.5, None),
        (42.142, 0.6, 1.92286),  # 15
        (8.493, 0.49, None),
        (-59.394, 1.25, 1.48749),
        (-7.856, -0.1, None),
        (0.0, d19, None),
        (12.4, 1.75, 1.48749),  # 20
        (601.583, d21, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.87, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))

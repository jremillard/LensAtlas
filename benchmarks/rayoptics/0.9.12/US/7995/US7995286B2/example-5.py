"""Zoom lens, 10 elements, 5.13 to 49.41 mm, f/3.6 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d11, d18, d20
    1: (0.65, 15.21, 4.24, 5.44),
    2: (0.8, 12.49, 4.6, 6.2),
    3: (0.19, 11.17, 6.36, 6.33),
    4: (13.92, 3.6, 6.36, 9.36),
    5: (19.81, 0.58, 11.71, 4.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, 3.64792e-08, -7.41911e-10),
    7: (-2.03829, 0.00159317, -9.70842e-06, 1.22842e-06, 0.0),
    13: (-3.50406, 0.00275758, -9.1363e-05, 7.38333e-06, 0.0),
    14: (-38.6721, 0.000139448, 4.77069e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.72, 0.8, 1.84666),  # 1
        (22.378, 2.8, 1.48749),
        (-2413.968, 0.15, None),
        (22.14, 2.05, 1.6968),
        (83.533, d5, None),  # 5
        (68.05, 0.8, 1.84862),
        (5.364, 2.93, None),
        (-18.471, 0.5, 1.883),
        (22.226, 0.18, None),
        (12.601, 1.3, 1.92286),  # 10
        (-109.743, d11, None),
        (0.0, 0.43, None),
        (5.008, 1.5, 1.58313),
        (-28.428, 0.4, None),
        (7.352, 1.1, 1.48749),  # 15
        (6.298, 0.5, 1.94595),
        (3.76, 0.35, None),
        (0.0, d18, None),
        (11.018, 1.75, 1.497),
        (-39.365, d20, None),  # 20
        (0.0, 0.7, 1.51633),
        (0.0, 1.13, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))

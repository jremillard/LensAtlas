"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d15
    1: (15.96, 2.19, 2.82),
    2: (5.13, 7.66, 2.93),
    3: (0.15, 19.97, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000253566, -2.07621e-06, -3.88389e-09),
    2: (-0.546, -1.13683e-05, 5.74739e-06, -1.99026e-07),
    6: (0.0, -0.000556687, 6.21295e-06, -2.89537e-06),
    7: (0.0, 0.000281306, 2.83352e-06, -1.94223e-06),
    15: (0.0, 0.00015, -3e-06, 0.0),
    16: (0.0, -0.000334054, -4.65676e-05, 0.0),
    17: (0.0, 0.000561769, -6.17268e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-25.246, 0.85, 1.85135),  # 1
        (6.661, 1.3, None),
        (11.588, 1.8, 2.0018),
        (43.65, d4, None),
        (0.0, 0.0, None),  # 5
        (4.807, 1.8, 1.85135),
        (-74.147, 0.1, None),
        (41.412, 1.4, 2.00069),
        (3.802, 0.4, None),
        (5.783, 1.3, 1.497),  # 10
        (-17.482, 0.5, None),
        (0.0, d12, None),
        (-120.63, 0.6, 1.864),
        (11.0, 2.3, 1.73077),
        (-10.84, d15, None),  # 15
        (-9.8, 0.85, 1.5254),
        (-29.256, 0.1, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))

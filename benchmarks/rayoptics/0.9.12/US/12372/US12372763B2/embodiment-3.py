"""Zoom lens, 21 elements, 7.8 to 170.11 mm, f/1.8 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.39  # no value depends on it

POSITIONS = {  # d11, d18, d21, d23
    1: (0.39, 60.06, 6.57, 3.75),
    2: (33.23, 13.48, 15.95, 8.1),
    3: (55.49, 11.78, 1.42, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (-0.695534, 1.29096e-06, 3.74923e-10, 5.46374e-12, -1.71339e-14, 9.53627e-18),
}  # fmt: skip


def rows(d11, d18, d21, d23):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-190.007, 2.3, 1.72047),  # 1
        (156.768, 4.87, None),
        (694.892, 2.2, 1.84666),
        (275.524, 8.7, 1.43875),
        (-179.515, 0.4, None),  # 5
        (166.357, 10.9, 1.43387),
        (-137.515, 7.02, None),
        (130.075, 7.65, 1.5924),
        (-477.969, 0.15, None),
        (62.052, 6.2, 1.72916),  # 10
        (125.67, d11, None),
        (65.339, 1.0, 1.883),
        (14.55, 6.16, None),
        (-44.448, 6.77, 1.8081),
        (-12.423, 0.75, 1.883),  # 15
        (88.606, 0.18, None),
        (30.523, 2.44, 1.6668),
        (92.262, d18, None),
        (-37.712, 0.75, 1.757),
        (67.757, 2.32, 1.84649),  # 20
        (-717.839, d21, None),
        (93.745, 4.84, 1.64),
        (-45.035, d23, None),
        (0.0, 2.0, None),
        (56.188, 6.38, 1.51742),  # 25
        (-36.997, 1.0, 1.834),
        (-181.518, 3.0, None),
        (0.0, 17.45, 1.83481),
        (0.0, 17.27, None),
        (-50.475, 3.08, 1.59551),  # 30
        (-31.933, 0.14, None),
        (-153.829, 0.8, 1.801),
        (36.989, 5.2, 1.51823),
        (-76.826, 0.15, None),
        (100.83, 6.31, 1.48749),  # 35
        (-24.223, 0.85, 1.883),
        (-69.487, 0.22, None),
        (55.839, 4.17, 1.51633),
        (-68.775, 4.5, None),
        (0.0, 33.0, 1.60859),  # 40
        (0.0, 13.2, 1.51633),
        (0.0, 6.95, None),  # 42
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
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
print(json.dumps(out))

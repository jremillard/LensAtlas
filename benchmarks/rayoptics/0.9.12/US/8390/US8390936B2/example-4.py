"""Zoom lens, 13 elements, 4.95 to 97.86 mm, f/2.85 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d23, d25
    1: (0.7, 26.08, 7.79, 1.55, 2.01, 7.39),
    2: (22.07, 8.15, 3.75, 0.87, 2.84, 13.27),
    3: (41.23, 1.85, 1.1, 4.93, 22.51, 5.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.50703, -5.55503e-05, 2.81063e-07, -5.68817e-08, 2.12024e-09),
    24: (0.482475, -2.45796e-05, 2.23972e-07, -3.98282e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (69.519, 1.8, 1.8061),  # 1
        (35.653, 6.2, 1.497),
        (5960.101, 0.2, None),
        (36.095, 4.2, 1.60311),
        (165.797, d5, None),  # 5
        (52.5, 1.0, 1.883),
        (10.848, 2.3, None),
        (42.702, 0.8, 1.883),
        (10.138, 3.65, None),
        (-27.807, 0.7, 1.8061),  # 10
        (165.235, 0.2, None),
        (22.393, 2.4, 1.92286),
        (-88.493, d13, None),
        (0.0, d14, None),
        (9.85, 3.2, 1.58313),  # 15
        (-51.755, 3.31, None),
        (54.205, 0.8, 1.76182),
        (8.79, 0.5, None),
        (17.094, 0.7, 2.008),
        (12.677, 2.7, 1.69895),  # 20
        (-49.03, d21, None),
        (-32.233, 0.7, 1.51633),
        (-104.135, d23, None),
        (17.882, 2.5, 1.58313),
        (-116.206, d25, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 2.0, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))

"""Zoom lens, 13 elements, 5.12 to 97.73 mm, f/2.83 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d24, d26, d28
    1: (0.7, 27.52, 7.85, 4.48, 8.41, 0.996076),
    2: (20.73, 12.08, 3.81, 4.85, 13.6, 1.005208),
    3: (45.71, 1.96, 1.1, 28.23, 8.58, 1.013144),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.450746, -7.56392e-05, 6.03037e-07, -7.75261e-08, 2.12024e-09),
}  # fmt: skip


def rows(d5, d13, d14, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (86.433, 1.8, 1.8061),  # 1
        (41.692, 6.25, 1.497),
        (-480.535, 0.2, None),
        (37.627, 4.1, 1.60311),
        (126.596, d5, None),  # 5
        (43.256, 1.0, 1.883),
        (10.771, 2.1, None),
        (31.081, 0.8, 1.883),
        (9.486, 3.6, None),
        (-28.214, 0.7, 1.8061),  # 10
        (107.446, 0.2, None),
        (20.755, 2.4, 1.92286),
        (-121.587, d13, None),
        (0.0, d14, None),
        (9.768, 3.2, 1.58313),  # 15
        (-53.234, 2.73, None),
        (36.132, 0.7, 1.8061),
        (9.566, 0.5, None),
        (17.292, 0.7, 2.00069),
        (8.781, 2.7, 1.71999),  # 20
        (-31.232, 0.4, None),
        (-203.125, 0.7, 1.6968),
        (61.553, 0.3, None),
        (0.0, d24, None),
        (20.699, 1.8, 1.58313),  # 25
        (187.324, d26, None),
        (0.0, 1.0, 1.51633),
        (0.0, d28, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))

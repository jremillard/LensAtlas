"""Zoom lens, 13 elements, 6.1 to 89.99 mm, f/2.9 to 4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d24, d26
    1: (0.7, 19.78, 1.5, 8.76, 5.58, 1.904159),
    2: (23.5, 3.83, 3.55, 8.45, 11.94, 1.902644),
    3: (38.58, 1.53, 3.65, 20.13, 3.44, 1.894502),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-1415.07, -5.53469e-05, 7.53066e-06, -1.4927e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (70.9695, 1.3, 1.8061),  # 1
        (32.9073, 4.5, 1.496999),
        (-111.7649, 0.1, None),
        (26.742, 2.4, 1.603112),
        (52.6149, d5, None),  # 5
        (28.2339, 0.7, 1.882997),
        (6.139, 2.6, None),
        (-22.7407, 0.6, 1.696797),
        (23.8455, 0.4, None),
        (12.0313, 1.7, 1.92286),  # 10
        (37.6285, d11, None),
        (0.0, 1.5, None),
        (13.813, 2.0, 1.6935),
        (-95.8833, 3.0, None),
        (51.595, 0.6, 1.84666),  # 15
        (10.7382, 0.272, None),
        (11.7596, 1.7, 1.603112),
        (-18.7628, d18, None),
        (29.5071, 1.2, 1.761821),
        (51.5358, 0.6, 1.603112),  # 20
        (10.0344, d21, None),
        (18.6244, 3.2, 1.804),
        (-12.1545, 0.6, 1.805181),
        (-54.279, d24, None),
        (0.0, 1.2, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))

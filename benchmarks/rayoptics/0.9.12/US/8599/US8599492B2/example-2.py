"""Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.42 to 5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 14.84, 1.03, 6.44, 1.011062),
    2: (7.44, 3.34, 1.61, 10.84, 1.006152),
    3: (16.81, 1.14, 16.03, 3.09, 1.01918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.895e-05, -5.322e-09, -5.387e-10, 7.504e-12, -3.565e-14),
    16: (0.0, -0.0004268, 6.707e-05, 4.144e-06, -1.379e-07, 0.0),
    17: (0.0, 0.0008274, 9.818e-05, 9.399e-06, 0.0, 0.0),
    18: (0.0, -7.986e-05, -2.982e-05, -3.121e-07, 0.0, 0.0),
    19: (0.0, 4.39e-05, -5.332e-05, 3.53e-07, -4.469e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (16.003, 0.7, 1.846663),  # 1
        (13.434, 0.01, 1.514),
        (13.434, 4.71, 1.496997),
        (-128.866, d4, None),
        (-179.392, 0.7, 1.883),  # 5
        (6.275, 3.13, None),
        (-33.57, 0.55, 1.548137),
        (7.482, 0.01, 1.514),
        (7.482, 2.64, 1.92286),
        (27.448, d10, None),  # 10
        (0.0, 0.5, None),
        (5.216, 2.01, 1.72916),
        (-23.471, 0.01, 1.514),
        (-23.471, 0.5, 1.784719),
        (9.538, 1.15, None),  # 15
        (41.22, 1.0, 1.883),
        (123.18, d17, None),
        (12.598, 1.81, 1.496997),
        (-101.438, d19, None),
        (0.0, 1.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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

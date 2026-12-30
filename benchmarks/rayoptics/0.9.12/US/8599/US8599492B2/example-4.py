"""Zoom lens, 12 elements, 4.6 to 43.7 mm, f/3.43 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.63, 18.04, 2.23, 3.11, 1.017658),
    2: (8.04, 5.15, 2.61, 7.89, 1.021507),
    3: (19.13, 1.05, 11.68, 3.64, 1.009418),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.065e-05, 2.877e-08, -9.368e-10, 1.076e-11, -4.761e-14),
    16: (0.0, -0.005804, -0.0007991, 1.242e-05, -7.317e-06, 0.0),
    17: (0.0, -0.004181, -0.0008608, 4.796e-05, 0.0, 0.0),
    18: (0.0, -0.0006299, 6.833e-05, -2.418e-06, 0.0, 0.0),
    19: (0.0, -0.000735, 6.507e-05, -1.989e-06, -1.485e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (18.677, 0.7, 1.92286),  # 1
        (16.177, 0.01, 1.514),
        (16.177, 3.73, 1.496997),
        (-128.626, d4, None),
        (-159.422, 0.7, 1.903658),  # 5
        (7.081, 3.65, None),
        (-22.0, 0.55, 1.496997),
        (9.491, 0.01, 1.514),
        (9.491, 1.73, 1.92286),
        (39.717, d10, None),  # 10
        (0.0, 0.5, None),
        (4.356, 4.6, 1.617998),
        (-6.165, 0.01, 1.514),
        (-6.165, 0.5, 1.903658),
        (18.318, 0.73, None),  # 15
        (6.021, 1.03, 1.883),
        (5.631, d17, None),
        (11.817, 1.55, 1.496997),
        (415.766, d19, None),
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

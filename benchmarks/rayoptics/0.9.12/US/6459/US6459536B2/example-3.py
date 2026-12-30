"""Zoom lens, 7 elements, 39.33 to 115.83 mm, f/3.81 to 11.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.49, 7.020741),
    2: (6.66, 30.67339),
    3: (2.11, 71.250841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (7.5594, -5.6772e-05, -5.287e-07, 7.1209e-09, -8.5759e-11, 0.0),
    9: (8.3394, 1.7453e-05, 9.9323e-08, -2.4666e-10, 3.4004e-11, -3.6578e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-30.0, 1.3, 1.6668),  # 1
        (-69.52, 1.2, None),
        (81.83, 2.3, 1.5842),
        (136.38, 5.61, None),
        (31.24, 1.04, 1.834),  # 5
        (16.0, 4.57, 1.5182),
        (-15.92, 1.0, None),
        (0.0, d8, None),
        (-90.3, 2.52, 1.5842),
        (-50.33, 3.85, None),  # 10
        (-90.16, 1.38, 1.6516),
        (-403.64, 4.45, None),
        (-14.12, 1.67, 1.7292),
        (-67.39, d14, None),  # 14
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

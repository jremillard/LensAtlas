"""Zoom lens, 13 elements, 4.42 to 137.3 mm, f/3.5 to 5.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d24, d26
    1: (0.78, 31.98, 8.9, 2.45, 6.6, 7.55, 0.490864),
    2: (15.32, 13.65, 1.0, 9.19, 7.69, 9.74, 0.486604),
    3: (57.94, 0.91, 0.51, 12.33, 11.01, 6.16, 0.479325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0390568, -1.6879e-05, 3.95543e-06, 2.36638e-09, 2.62605e-10),
    14: (47.4952, 0.000177412, 6.42921e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (101.828, 1.3, 1.8061),  # 1
        (44.651, 4.67, 1.497),
        (-544.759, 0.18, None),
        (44.221, 3.53, 1.60311),
        (223.997, d5, None),  # 5
        (130.037, 0.7, 1.83481),
        (8.388, 4.82, None),
        (-31.438, 0.55, 1.7725),
        (26.043, 0.2, None),
        (16.571, 2.07, 1.92286),  # 10
        (81.582, d11, None),
        (0.0, d12, None),
        (9.527, 3.13, 1.55332),
        (-100.156, 2.38, None),
        (25.317, 0.55, 1.64769),  # 15
        (9.112, 0.3, None),
        (12.844, 0.5, 1.84666),
        (9.629, 1.88, 1.51633),
        (-33.803, d19, None),
        (-46.756, 0.7, 1.48749),  # 20
        (14.142, d21, None),
        (16.794, 2.6, 1.83481),
        (-25.067, 0.45, 1.94595),
        (-82.741, d24, None),
        (0.0, 0.6, 1.51633),  # 25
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

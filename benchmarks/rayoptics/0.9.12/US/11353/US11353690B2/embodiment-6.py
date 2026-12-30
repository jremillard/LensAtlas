"""Zoom lens, 14 elements, 24.73 to 67.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d22, d26
    1: (27.38, 1.16, 2.92, 4.24, 1.0, 17.983635),
    2: (9.25, 3.25, 2.86, 11.15, 6.32, 21.909387),
    3: (1.0, 8.04, 5.39, 18.02, 1.03, 50.565973),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 6.09055e-05, 5.60809e-08, 1.15563e-08, -3.57588e-11),
    16: (0.0, 3.57559e-05, -4.4735e-09, 6.77547e-09, -4.71633e-11),
    26: (0.0, 1.08912e-06, -1.69239e-08, 4.92999e-11, -5.25597e-14),
}  # fmt: skip


def rows(d5, d10, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (56.084, 2.39, 1.64),  # 1
        (23.954, 12.15, None),
        (-250.581, 2.0, 1.741),
        (31.004, 6.0, 1.8081),
        (45.851, d5, None),  # 5
        (26.002, 1.42, 1.874),
        (13.692, 8.44, 1.816),
        (-193.145, 4.32, None),
        (31.938, 2.46, 1.8515),
        (139.412, d10, None),  # 10
        (135.58, 0.8, 1.5927),
        (16.446, d12, None),
        (0.0, 0.1, None),
        (23.592, 1.65, 1.43875),
        (128.239, 1.98, None),  # 15
        (-24.98, 1.12, 1.741),
        (19.504, 4.59, 1.43875),
        (-16.386, d18, None),
        (44.545, 6.34, 1.53775),
        (-34.913, 0.2, None),  # 20
        (-78.92, 1.5, 1.53775),
        (-59.065, d22, None),
        (-159.676, 1.09, 1.72916),
        (23.468, 8.57, None),
        (50.846, 5.35, 1.874),  # 25
        (-499.293, d26, None),  # 26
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

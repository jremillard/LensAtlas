"""Zoom lens, 6 elements, 39.14 to 116.391 mm, f/4.63 to 10.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 3.629, 15.875, 8.71521),
    2: (5.22, 7.154, 7.413, 31.16191),
    3: (10.031, 9.533, 2.0, 69.138642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5467, 7.4795e-05, 2.8267e-07, -1.3292e-09, 2.033e-11),
    12: (-1.1771, 2.3389e-05, 1.1536e-07, -1.0179e-09, 1.0519e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-48.1609, 1.8, 1.78472),  # 1
        (-1306.4491, 0.15, None),
        (22.3751, 2.3, 1.51823),
        (75.4689, d4, None),
        (24.3055, 2.1, 1.6727),  # 5
        (85.6262, 0.9, None),
        (0.0, d7, None),
        (-17.3624, 1.6, 1.78472),
        (-26.5734, 3.7951, None),
        (60.013, 3.8, 1.456),  # 10
        (-17.9309, d11, None),
        (-13.805, 1.9, 1.43875),
        (59.7273, d13, None),  # 13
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

"""Zoom lens, 14 elements, 36 to 103.125 mm, f/3.58 to 4.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d24
    1: (2.5903, 16.0884, 4.4408, 40.800743),
    2: (10.5946, 9.5081, 3.5345, 52.39311),
    3: (17.3498, 3.9342, 2.7827, 62.01408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.166e-06, -4.812e-08, 2.537e-10, -9.32e-13),
}  # fmt: skip


def rows(d5, d12, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (180.743, 2.125, 1.86074),  # 1
        (66.263, 7.5, 1.5168),
        (-139.691, 0.125, None),
        (39.816, 5.0, 1.7481),
        (151.38, d5, None),  # 5
        (46.679, 1.5, 1.67025),
        (13.384, 5.5, None),
        (-23.407, 1.25, 1.7481),
        (29.635, 2.625, 1.86074),
        (104.439, 0.125, None),  # 10
        (24.557, 1.875, 1.80458),
        (33.346, d12, None),
        (33.953, 5.5, 1.51835),
        (-16.461, 1.25, 1.80384),
        (-32.132, d15, None),  # 15
        (20.006, 6.125, 1.50137),
        (-34.403, 3.0, 1.79631),
        (40.594, 5.125, None),
        (95.867, 4.875, 1.65844),
        (-27.662, 0.125, None),  # 20
        (95.737, 3.375, 1.62041),
        (-95.737, 3.25, None),
        (-17.655, 1.25, 1.79668),
        (-61.763, d24, None),  # 24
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

"""Zoom lens, 9 elements, 28.84 to 78 mm, f/4.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12, d18
    1: (3.269, 0.341, 13.14, 4.20794),
    2: (2.397, 1.213, 6.88, 21.478999),
    3: (3.09, 0.52, 2.507, 51.046727),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.0209e-05, -5.9663e-09, -2.1208e-09),
}  # fmt: skip


def rows(d2, d8, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-29.935, 1.3, 1.65844),  # 1
        (276.982, d2, None),
        (29.323, 2.447, 1.60342),
        (-875.557, 1.912, None),
        (-17.829, 2.088, 1.834),  # 5
        (-61.216, 0.179, None),
        (125.064, 3.688, 1.51633),
        (-20.368, d8, None),
        (27.111, 5.774, 1.53996),
        (-10.124, 1.2, 1.8061),  # 10
        (-18.618, 0.8, None),
        (0.0, d12, None),
        (-39.357, 3.517, 1.59551),
        (-14.726, 1.092, None),
        (-16.637, 1.193, 1.744),  # 15
        (-43.461, 4.546, None),
        (-12.395, 1.8, 1.6968),
        (-62.066, d18, None),  # 18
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

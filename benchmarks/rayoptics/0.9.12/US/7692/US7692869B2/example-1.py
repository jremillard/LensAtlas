"""Zoom lens, 13 elements, 7.08 to 70.69 mm, f/2.88 to 5.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d15, d25, d29
    1: (0.615, 16.991, 1.335, 4.96),
    2: (13.418, 1.382, 2.118, 19.788),
    3: (19.757, 0.5, 20.788, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.000141595, -6.37065e-07, -5.48333e-08),
    17: (0.0, -3.5159e-05, 1.29793e-07, 0.0),
    23: (0.0, 0.000681281, 3.75723e-06, 3.8931e-08),
    26: (0.0, -0.000224288, -8.50404e-06, 0.0),
    27: (0.0, -0.000242179, -9.11275e-06, 4.69272e-08),
}  # fmt: skip


def rows(d6, d15, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (34.778, 0.8, 1.84719),  # 1
        (21.726, 0.2, None),
        (21.688, 2.818, 1.4875),
        (203.496, 0.2, None),
        (26.151, 2.257, 1.67357),  # 5
        (153.926, d6, None),
        (1473.057, 0.8, 1.87514),
        (8.012, 2.526, None),
        (0.0, 4.9, 1.84666),
        (0.0, 4.9, 1.84666),  # 10
        (0.0, 1.491, None),
        (-9.445, 0.7, 1.67291),
        (24.074, 0.231, None),
        (26.688, 1.755, 1.84666),
        (-19.389, d15, None),  # 15
        (0.0, 0.5, None),
        (7.811, 2.308, 1.55338),
        (52.129, 2.866, None),
        (7.995, 3.633, 1.497),
        (-7.376, 1.963, 1.84666),  # 20
        (164.483, 1.333, None),
        (-21.475, 1.0, 1.883),
        (17.966, 0.5, None),
        (13.097, 2.445, 1.71252),
        (226.395, d25, None),  # 25
        (88.719, 2.318, 1.53048),
        (-24.39, 0.5, None),
        (-17.028, 1.649, 1.84666),
        (-19.743, d29, None),
        (0.0, 1.357, 1.5168),  # 30
        (0.0, 1.0, None),  # 31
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

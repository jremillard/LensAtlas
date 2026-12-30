"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.5 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d32
    1: (2.6, 22.3, 2.19, 11.27, 38.006358),
    2: (24.07, 10.0, 8.89, 4.58, 54.537649),
    3: (45.72, 2.95, 12.06, 1.4, 67.102102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.0123e-05, -7.1285e-08, 1.9714e-10, -2.5487e-13),
    24: (0.0, 1.5333e-06, -2.031e-09, 4.2995e-10, -1.0927e-12),
}  # fmt: skip


def rows(d5, d14, d19, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (193.9082, 1.8, 1.801),  # 1
        (49.687, 9.0, 1.48749),
        (-224.791, 0.1, None),
        (46.956, 6.0, 1.62041),
        (316.9778, d5, None),  # 5
        (216.4231, 0.05, 1.55389),
        (206.1173, 1.2, 1.7725),
        (12.4404, 5.34, None),
        (-37.9219, 0.9, 1.7725),
        (35.3821, 0.1, None),  # 10
        (23.8316, 4.6, 1.7552),
        (-28.0304, 0.1, None),
        (-27.3391, 0.8, 1.7725),
        (-617.9568, d14, None),
        (27.3384, 2.8, 1.48749),  # 15
        (-23.5648, 0.1, None),
        (27.017, 3.2, 1.497),
        (-18.0824, 0.8, 1.8044),
        (271.523, d19, None),
        (-31.5712, 0.8, 1.7725),  # 20
        (28.147, 0.05, None),
        (27.0514, 2.6, 1.7552),
        (330.4626, d23, None),
        (73.4933, 0.05, 1.55389),
        (72.6785, 1.1, 1.7725),  # 25
        (24.2461, 0.1, None),
        (24.6955, 7.0, 1.6968),
        (-24.4542, 0.1, None),
        (-388.8859, 4.0, 1.5168),
        (-28.741, 1.45, None),  # 30
        (-17.9015, 1.1, 1.7552),
        (-47.2127, d32, None),  # 32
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

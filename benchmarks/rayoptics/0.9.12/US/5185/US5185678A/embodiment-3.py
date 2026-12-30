"""Zoom lens, 18 elements, 36 to 195 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d32, d34
    1: (0.55, 20.268, 5.3, 2.0, 40.879043),
    2: (20.404, 11.499, 1.95, 5.35, 50.647816),
    3: (36.813, 2.0, 1.5, 5.8, 62.145203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -4.4131e-05, -3.1599e-08, -1.6773e-09, 4.6907e-11, -3.9101e-13),
}  # fmt: skip


def rows(d5, d14, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (85.376, 1.8, 1.84666),  # 1
        (51.536, 8.2, 1.58913),
        (532.11, 0.15, None),
        (45.991, 6.7, 1.5168),
        (183.389, d5, None),  # 5
        (72.67, 1.2, 1.85),
        (17.0, 5.2, None),
        (-284.797, 2.7, 1.75),
        (-34.5, 1.2, 1.7725),
        (44.093, 1.5, None),  # 10
        (24.969, 3.1, 1.76182),
        (-423.979, 1.8, None),
        (-30.323, 1.2, 1.7545),
        (138.637, d14, None),
        (0.0, 1.25, None),  # 15
        (44.821, 2.5, 1.5168),
        (721.095, 0.1, None),
        (39.749, 3.2, 1.51823),
        (-140.394, 0.15, None),
        (46.151, 2.8, 1.5168),  # 20
        (-88.895, 2.5, None),
        (-31.515, 1.2, 1.84666),
        (-339.268, d23, None),
        (45.729, 3.4, 1.51823),
        (-45.729, 0.15, None),  # 25
        (95.302, 3.0, 1.51823),
        (-44.311, 3.75, None),
        (-85.0, 0.035, 1.5179),
        (-65.0, 1.4, 1.85),
        (29.138, 1.2, None),  # 30
        (52.452, 3.0, 1.67339),
        (-128.957, d32, None),
        (-43.284, 1.88, 1.67),
        (-362.975, d34, None),  # 34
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

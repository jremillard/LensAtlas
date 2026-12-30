"""Zoom lens, 7 elements, 29.94 to 15.18 mm, f/4.39 to 3.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.77  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (0.03, 2.14, 6.33),
    2: (3.1, 2.81, 2.59),
    3: (7.48, 0.48, 0.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00055482, -6.7063e-05, 1.9924e-06, -2.8679e-08, 2.1129e-10),
    8: (0.0, 0.0014492, -5.2293e-05, 3.6304e-06, -1.0936e-07, 1.7587e-09),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (8.5227, 3.2648, 1.91),  # 1
        (8.5572, 0.8066, None),
        (-18.141, 0.42, 1.65),
        (14.4384, d4, None),
        (6.9142, 1.0224, 1.74),  # 5
        (-29.1766, 0.03, None),
        (22.9486, 0.55, 1.67),
        (7.0216, d8, None),
        (27.0482, 0.6036, 1.5),
        (-57.3354, 0.0, None),  # 10
        (-57.3354, 1.3721, 1.93),
        (-41.9373, d12, None),
        (-6.1084, 1.2323, 1.93),
        (-6.6345, 14.5, None),
        (0.0, 0.21, 1.52),  # 15
        (0.0, 0.29, None),  # 16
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

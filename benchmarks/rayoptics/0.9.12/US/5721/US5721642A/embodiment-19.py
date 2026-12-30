"""Zoom lens, 10 elements, 22.891 to 49 mm, f/3.97 to 5.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d20
    1: (27.37057, 3.43385, 48.5039),
    2: (11.99727, 8.59145, 58.71954),
    3: (1.93247, 5.24725, 72.12836),
    4: (30.51639, 0.28803, 48.50391),
    5: (15.09256, 5.49616, 58.71956),
    6: (5.19064, 1.98908, 72.1284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.2835, -7.84e-07, 1.26e-09, -4.73e-12, 1.94e-14),
}  # fmt: skip


def rows(d8, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (137.5419, 2.7692, 1.5168),  # 1
        (777.1284, 0.2769, None),
        (73.3356, 2.3077, 1.64),
        (14.8646, 7.8, None),
        (28.8487, 2.0, 1.6968),  # 5
        (21.1112, 2.0, None),
        (18.2571, 4.0, 1.73038),
        (24.0542, d8, None),
        (192.6173, 2.1357, 1.56384),
        (-34.0596, 0.9286, 1.79504),  # 10
        (-41.2855, d11, None),
        (0.0, 0.3, None),
        (18.8781, 2.729, 1.66755),
        (67.5287, 1.1706, None),
        (-29.6285, 5.5702, 1.75692),  # 15
        (29.1265, 1.0909, None),
        (-182.8014, 3.2751, 1.59319),
        (-27.2905, 0.7839, None),
        (-104.51, 1.8182, 1.5168),
        (-19.9302, d20, None),  # 20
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

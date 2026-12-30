"""Zoom lens, 7 elements, 28.382 to 54.882 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (13.4545, 6.782926),
    2: (7.3318, 20.90228),
    3: (3.3907, 38.476179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (5.262, 3.574e-05, -3.046e-07, 8.006e-09, -7.801e-11),
    11: (0.998, 3.507e-05, 2.243e-07, -2.217e-09, 4.325e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-56.0299, 1.2558, 1.7424),  # 1
        (33.1394, 3.0767, None),
        (18.7164, 3.2651, 1.61293),
        (-27.0709, 0.6907, None),
        (-14.7089, 2.386, 1.72342),  # 5
        (13.1072, 3.1395, 1.51823),
        (-18.8904, 0.1256, None),
        (33.7094, 2.5116, 1.5168),
        (-16.6435, 1.507, None),
        (0.0, d10, None),  # 10
        (-28.9901, 3.3907, 1.7424),
        (-19.7606, 4.5837, None),
        (-10.4588, 1.2558, 1.6228),
        (-86.9874, d14, None),  # 14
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

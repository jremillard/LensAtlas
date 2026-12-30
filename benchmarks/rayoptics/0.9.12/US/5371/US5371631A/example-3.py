"""Zoom lens, 9 elements, 20.99 to 34.98 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (1.0, 10.814, 4.116617),
    2: (2.267, 4.996, 14.318973),
    3: (1.415, 1.0, 26.273248),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 6.2703e-05, 1.8438e-07, 1e-09),
    16: (0.0, -2.6148e-05, 9.0155e-08, 9.1176e-10),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (47.2009, 1.711, 1.6516),  # 1
        (13.0061, 3.147, None),
        (19.7352, 5.639, 1.69895),
        (117.8357, 2.263, None),
        (-139.6521, 2.461, 1.7555),  # 5
        (28.941, 3.84, 1.788),
        (235.2346, d7, None),
        (31.0843, 1.954, 1.6968),
        (-27.4786, 0.366, None),
        (-15.2087, 3.017, 1.5927),  # 10
        (73.5809, 0.165, None),
        (0.0, 1.0, None),
        (70.3566, 3.848, 1.6968),
        (-14.3674, d14, None),
        (-31.3834, 2.655, 1.6583),  # 15
        (-17.8283, 3.282, None),
        (-12.0595, 1.7, 1.6968),
        (-182.1759, d18, None),  # 18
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

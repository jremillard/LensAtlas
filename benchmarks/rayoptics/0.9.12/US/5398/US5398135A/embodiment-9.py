"""Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.73, 7.572016),
    2: (7.98, 29.54347),
    3: (3.8, 65.74668),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.763827, 9.74224e-06, 2.78555e-08, 3.93125e-10, 1.52109e-11),
    10: (0.226492, -7.96697e-06, 1.71023e-07, -4.0419e-09, 2.47754e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.424, 2.43, 1.54814),  # 1
        (81.604, 1.46, None),
        (-18.83, 1.5, 1.883),
        (60.555, 1.69, None),
        (44.345, 4.95, 1.49831),  # 5
        (-23.875, 0.32, None),
        (43.193, 3.15, 1.497),
        (-19.959, d8, None),
        (-74.313, 3.07, 1.54072),
        (-17.417, 2.1, None),  # 10
        (-16.769, 1.5, 1.755),
        (-424.651, 4.04, None),
        (-12.849, 1.5, 1.497),
        (-31.168, d14, None),  # 14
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

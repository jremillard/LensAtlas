"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.58 mm, f/2.079 to 3.176. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (14.195, 1.6, 1.790095),
    2: (4.102, 6.028, 1.760849),
    3: (2.539, 8.016, 1.718889),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003888, -4.405e-06, 1.68e-07, -1.86e-09),
    8: (0.0, -0.0008333, 3.249e-05, -8.47e-06, 2.786e-07),
    9: (0.0, 8.804e-06, 4.337e-05, -1.022e-05, 4.034e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (39.25, 1.2, 1.66793),  # 1
        (5.7, 1.47, None),
        (16.306, 0.8, 1.7725),
        (4.887, 1.33, None),
        (6.574, 1.7, 1.80518),  # 5
        (12.616, d6, None),
        (0.0, 1.0, None),
        (6.152, 2.4, 1.60602),
        (-15.124, 0.1, None),
        (10.896, 2.0, 1.58913),  # 10
        (-10.896, 0.82, 1.68649),
        (4.3, 0.45, None),
        (11.234, 1.6, 1.51823),
        (-11.234, d14, None),
        (0.0, 4.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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

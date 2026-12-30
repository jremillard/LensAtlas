"""Zoom lens, 13 elements, 6.116 to 72.54 mm, f/2.93 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 35.55, 10.433, 2.0, 3.855054),
    2: (27.525, 8.725, 4.848, 7.585, 3.853214),
    3: (34.15, 2.1, 8.827, 3.606, 3.853416),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, -8.78519e-05, 1.48139e-07, -4.51864e-08, 1.45708e-09, -2.61614e-11, 1.0026e-13, 1.38543e-15),
    14: (-0.1137, -0.000130463, -5.48389e-06, 1.8619e-07, -1.10861e-08, 6.34762e-11, 1.75315e-12, -8.89225e-14),
    15: (-33.4907, -0.000295315, -1.4721e-07, 2.98028e-08, -6.2715e-09, 0.0, 0.0, 0.0),
    22: (0.0, 8.17119e-05, -1.21594e-06, 2.57351e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (75.665, 1.5, 1.84666),  # 1
        (41.431, 7.8, 1.497),
        (-184.655, 0.15, None),
        (34.07, 4.7, 1.7725),
        (78.443, d5, None),  # 5
        (78.443, 0.7, 1.835),
        (7.847, 4.8, None),
        (-29.0, 0.7, 1.6968),
        (-500.0, 0.26, None),
        (33.591, 2.8, 1.84666),  # 10
        (-27.471, 1.25, 1.60602),
        (43.0, d12, None),
        (0.0, 1.7, None),
        (15.058, 2.45, 1.60602),
        (-26.12, 4.56, None),  # 15
        (16.877, 1.8, 1.60311),
        (-700.0, 0.7, 1.84666),
        (10.369, d18, None),
        (14.915, 2.45, 1.6968),
        (-38.607, 1.2, 1.835),  # 20
        (300.0, 2.0, 1.5145),
        (-50.0, d22, None),
        (0.0, 2.7, 1.51633),
        (0.0, d24, None),  # 24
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

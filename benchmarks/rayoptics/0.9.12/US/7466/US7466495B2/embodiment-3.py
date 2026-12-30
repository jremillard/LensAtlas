"""Zoom lens, 9 elements, 5.5 to 44 mm, f/3.98 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.28  # no value depends on it

POSITIONS = {  # d9, d13, d16, d18
    1: (1.0, 15.601, 11.297, 1.0),
    2: (10.832, 5.769, 7.077, 5.22),
    3: (15.8, 0.8, 2.763, 9.535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.0969e-05, 1.1481e-06, -1.2631e-08, 6.2319e-11),
    7: (0.0, -4.8486e-05, 1.1708e-06, -1.3377e-08, 6.6728e-11),
    14: (0.0, 4.6611e-05, -1.1984e-05, 2.7155e-07, 6.2792e-08),
    15: (0.0, 0.00020486, -6.7357e-06, -4.5839e-07, 9.4235e-08),
    17: (0.0, -0.0001604, -2.2829e-06, -7.6631e-07, 5.5756e-08),
    18: (0.0, 2.8303e-07, -6.5476e-06, -2.7783e-08, 1.5501e-08),
}  # fmt: skip


def rows(d9, d13, d16, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (25.584, 0.88, 1.92286),  # 1
        (16.343, 4.362, None),
        (0.0, 7.25, 1.90366),
        (0.0, 7.25, 1.90366),
        (0.0, 0.2, None),  # 5
        (60.382, 3.0, 1.76802),
        (-60.165, 0.1, None),
        (15.789, 2.393, 1.618),
        (33.491, d9, None),
        (26.567, 0.5, 1.883),  # 10
        (7.622, 1.8, None),
        (-10.096, 0.5, 1.72916),
        (32.374, d13, None),
        (11.108, 1.5, 1.5247),
        (-27.399, 0.3, None),  # 15
        (0.0, d16, None),
        (17.245, 2.868, 1.76802),
        (-21.099, d18, None),
        (-12.219, 1.776, 1.84666),
        (8.771, 1.5, None),  # 20
        (14.415, 3.003, 1.618),
        (-8.798, 9.42, None),
        (0.0, 0.9, 1.5168),
        (0.0, 0.6, None),  # 24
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

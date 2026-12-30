"""Zoom lens, 12 elements, 3.33 to 31.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19, d26
    1: (0.6, 18.77, 7.88, 0.75, 1.18574),
    2: (11.04, 8.33, 5.87, 2.76, 1.19905),
    3: (17.37, 2.0, 6.16, 2.47, 1.1978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.58731, 2.8703e-06, 4.9911e-05, -1.3085e-05, 1.2928e-06, -4.7637e-08),
    12: (0.0, -0.00058227, 3.68e-05, -3.0895e-06, 1.0128e-07, 3.78e-09),
    13: (0.0, -0.00061004, 5.175e-05, -4.6951e-06, 2.121e-07, 0.0),
    17: (-1.5124, -0.00025472, 2.5912e-06, -9.8164e-08, 1.9181e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (37.8, 1.2, 1.84666),  # 1
        (23.129, 5.4, 1.497),
        (-163.0, 0.2, None),
        (20.034, 2.9, 1.72916),
        (54.78, d5, None),  # 5
        (48.107, 0.5, 1.883),
        (5.604, 3.2, None),
        (-7.391, 0.05, 1.51313),
        (-7.776, 0.75, 1.6968),
        (12.152, 1.6, 1.84666),  # 10
        (-21.786, d11, None),
        (27.563, 1.7, 1.68893),
        (-80.0, d13, None),
        (-12.843, 0.86, 1.84666),
        (28.447, 1.8, 1.6968),  # 15
        (-13.65, 0.2, None),
        (13.19, 0.05, 1.51313),
        (12.758, 2.75, 1.58313),
        (-12.758, d19, None),
        (0.0, 0.2, 1.5488),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 0.45, None),
        (0.0, 13.3, 1.51633),
        (0.0, 0.45, None),
        (0.0, 0.7, 1.51633),  # 25
        (0.0, d26, None),  # 26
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

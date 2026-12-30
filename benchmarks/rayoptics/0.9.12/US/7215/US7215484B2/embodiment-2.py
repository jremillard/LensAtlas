"""Zoom lens, 8 elements, 8.14 to 22.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d12, d14, d18
    1: (15.067, 6.933, 4.578, 0.63371),
    2: (6.304, 13.199, 3.935, 0.603473),
    3: (1.411, 23.052, 2.1, 0.58663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00033744, -2.0616e-06, -7.8255e-08, -4.1031e-09, 1.0916e-10, -1.3842e-12),
    7: (0.0, -0.00032997, 1.7339e-06, -6.3546e-07, 2.7596e-08, -3.681e-10, 0.0),
    13: (0.0, -5.481e-05, 8.1102e-06, -5.5235e-07, -1.8134e-08, 1.1391e-09, -1.9222e-11),
    14: (0.0, -2.1439e-05, 9.0505e-06, -1.0394e-06, 1.8183e-08, -1.2164e-10, -9.5739e-13),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (87.722, 0.95, 1.816),  # 1
        (7.915, 0.05, 1.51313),
        (6.92, 2.33, None),
        (11.631, 1.73, 1.84666),
        (27.306, d5, None),  # 5
        (0.0, 0.5, None),
        (8.232, 1.71, 1.76802),
        (-47.856, 0.45, 1.60342),
        (4.928, 2.14, 1.72916),
        (-58.967, 0.2, None),  # 10
        (9.918, 0.55, 1.71736),
        (4.389, d12, None),
        (30.106, 1.9, 1.6935),
        (-33.255, d14, None),
        (0.0, 0.43, 1.5488),  # 15
        (0.0, 0.39, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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

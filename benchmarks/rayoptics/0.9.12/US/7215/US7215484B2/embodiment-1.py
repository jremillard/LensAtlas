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
    1: (15.005, 7.016, 4.307, 0.62468),
    2: (5.97, 13.65, 3.603, 0.594203),
    3: (1.408, 22.801, 2.1, 0.579542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00044582, -1.508e-06, -2.5544e-07, 2.5486e-09, -5.7317e-11, 2.5315e-13),
    7: (0.0, -0.00033086, 2.0969e-06, -7.697e-07, 4.4874e-08, -1.0185e-09, 0.0),
    13: (0.0, -0.00028379, 1.5739e-05, -8.9194e-07, -1.6144e-08, 1.1044e-09, -2.6867e-11),
    14: (0.0, -0.00024299, 1.2696e-05, -9.7334e-07, 7.6427e-09, -1.3462e-10, -1.0706e-12),
}  # fmt: skip


def rows(d5, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (153.079, 0.95, 1.883),  # 1
        (7.847, 0.05, 1.51313),
        (6.691, 2.02, None),
        (11.862, 1.89, 1.84666),
        (43.804, d5, None),  # 5
        (0.0, 0.5, None),
        (8.567, 1.74, 1.76802),
        (-32.146, 0.45, 1.60342),
        (5.047, 2.34, 1.72916),
        (-44.729, 0.26, None),  # 10
        (10.109, 0.55, 1.71736),
        (4.431, d12, None),
        (29.514, 2.0, 1.525),
        (-23.0, d14, None),
        (0.0, 0.39, 1.5488),  # 15
        (0.0, 0.43, None),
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

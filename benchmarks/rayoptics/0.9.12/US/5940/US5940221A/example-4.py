"""Zoom lens, 11 elements, 4.146 to 56.015 mm, f/1.46 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 20.525, 6.6027, 2.0092, 4.809845),
    2: (15.415, 5.81, 2.3611, 6.2506, 4.824392),
    3: (18.717, 2.508, 5.0594, 3.5524, 4.804428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.58204e-06, 4.90455e-07, -3.25453e-07, -3.18054e-09),
    11: (0.0, -0.000120901, -5.56104e-07, 2.86555e-08, -8.21303e-10),
    12: (0.0, 0.000227026, -8.78416e-07, 4.07997e-08, -9.77749e-10),
    15: (0.0, -0.000168009, -1.13387e-06, 2.53391e-08, -8.39088e-10),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (45.927, 1.2, 1.84666),  # 1
        (23.81, 7.2, 1.60311),
        (-258.414, 0.2, None),
        (21.623, 4.2, 1.6779),
        (67.283, d5, None),  # 5
        (67.283, 0.8, 1.7725),
        (5.86, 3.4, None),
        (-9.477, 0.8, 1.66547),
        (6.763, 2.8, 1.80518),
        (291.397, d10, None),  # 10
        (9.754, 4.6, 1.60602),
        (-13.403, 0.65, None),
        (-25.81, 0.8, 1.80518),
        (25.81, d14, None),
        (17.895, 3.8, 1.60602),  # 15
        (-8.0, 0.8, 1.80518),
        (-13.0, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, d19, None),  # 19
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

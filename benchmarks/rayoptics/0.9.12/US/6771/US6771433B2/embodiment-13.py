"""Zoom lens, 7 elements, 5.46 to 10.29 mm, f/2.76 to 3.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (10.01, 1.46, 4.54, 0.9995325),
    2: (5.73, 4.39, 4.367, 0.9995448),
    3: (2.28, 7.2, 4.954, 1.000161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, -0.00141341, -8.23203e-05, 3.51562e-06, -4.08048e-07, -2.02424e-08, 1.46185e-09, 8.49258e-11, -8.86489e-12),
    6: (0.0, -0.000106275, 7.68066e-06, 1.00953e-06, -4.21879e-08, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.000901094, 6.60691e-05, -4.27954e-07, 6.21148e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.000307368, 2.58407e-05, -1.98853e-06, 6.58622e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (128.673, 1.0, 1.8061),  # 1
        (4.108, 1.5, None),
        (8.797, 1.75, 1.84666),
        (56.875, d4, None),
        (0.0, 1.0, None),  # 5
        (5.276, 2.39, 1.72342),
        (-16.39, 0.23, None),
        (-10.483, 0.8, 1.80518),
        (5.803, 0.21, None),
        (7.974, 2.29, 1.5168),  # 10
        (-9.846, d11, None),
        (13.22, 1.55, 1.48749),
        (132.376, d13, None),
        (0.0, 3.25, 1.5168),
        (0.0, d15, None),  # 15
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

"""Zoom lens, 18 elements, 17.5 to 82.48 mm, f/3.61 to 4.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.87  # no value depends on it

POSITIONS = {  # d5, d14, d21, d26, d32
    1: (2.3, 18.47, 1.08, 9.41, 36.91636),
    2: (17.58, 8.11, 5.97, 4.52, 44.656617),
    3: (32.49, 1.56, 9.29, 1.2, 49.637481),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-18.5891, 1.33203e-05, -4.15302e-08, 9.68962e-11, -8.34696e-14),
    28: (0.104449, 3.09979e-06, -2.93942e-09, -7.21339e-12, -2.07062e-13),
}  # fmt: skip


def rows(d5, d14, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (138.366, 1.8, 1.84666),  # 1
        (51.329, 7.9, 1.772499),
        (1842.315, 0.12, None),
        (43.285, 4.3, 1.733997),
        (94.213, d5, None),  # 5
        (96.073, 0.05, 1.52421),
        (79.853, 1.2, 1.772499),
        (12.044, 6.04, None),
        (-45.6, 1.0, 1.772499),
        (24.054, 0.15, None),  # 10
        (19.529, 4.9, 1.740769),
        (-29.817, 0.4, None),
        (-22.975, 1.0, 1.696797),
        (-489.926, d14, None),
        (0.0, 1.5, None),  # 15
        (32.59, 0.9, 1.834807),
        (16.456, 2.9, 1.48749),
        (-67.158, 0.15, None),
        (26.607, 3.1, 1.48749),
        (-18.935, 1.0, 1.84666),  # 20
        (-26.83, d21, None),
        (-49.626, 2.0, 1.84666),
        (-17.431, 0.8, 1.72342),
        (93.982, 4.5, None),
        (-18.206, 1.2, 1.51633),  # 25
        (-29.578, d26, None),
        (-5922.176, 4.3, 1.583126),
        (-27.532, 0.15, None),
        (101.045, 5.3, 1.496999),
        (-23.723, 1.72, None),  # 30
        (-19.779, 1.5, 1.84666),
        (-35.86, d32, None),  # 32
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

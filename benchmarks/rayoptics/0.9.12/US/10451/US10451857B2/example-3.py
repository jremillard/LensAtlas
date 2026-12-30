"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.34, 11.06, 7.55, 1.06, 32.085),
    2: (9.27, 4.06, 4.72, 1.77, 38.248),
    3: (9.38, 0.8, 0.8, 2.5, 44.507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 8.0309e-05, -1.6071e-07, 2.4996e-10, -4.0536e-14, -4.3525e-16, 7.4081e-19, -4.8502e-22),
    4: (0.0, 7.484e-05, -7.8566e-08, -1.51e-10, 7.6378e-13, 8.6766e-16, -6.2556e-18, 6.1093e-21),
    27: (0.062282, 2.2166e-05, 5.3239e-08, -1.8252e-10, -3.1594e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (48.317, 2.3, 1.834),  # 1
        (26.507, 6.7, None),
        (-49.145, 4.0, 1.53159),
        (-93.737, 4.2, None),
        (107.867, 2.0, 1.84666),  # 5
        (29.68, d6, None),
        (57.965, 6.84, 1.74077),
        (-49.565, 0.3, None),
        (-119.866, 1.5, 1.497),
        (19.136, 6.92, None),  # 10
        (-41.223, 5.43, 1.64769),
        (-16.675, 1.8, 1.7725),
        (-77.854, d13, None),
        (93.718, 6.0, 1.72),
        (-145.518, d15, None),  # 15
        (30.927, 3.5, 1.6935),
        (79.686, 11.4, None),
        (18.447, 4.37, 1.497),
        (-190.324, 0.39, None),
        (0.0, d20, None),  # 20
        (195.779, 1.5, 1.834),
        (10.964, 4.89, 1.48749),
        (-97.137, 2.66, None),
        (-14.751, 1.6, 1.8061),
        (-29.458, 0.3, None),  # 25
        (101.453, 4.7, 1.51633),
        (-16.829, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

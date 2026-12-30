"""Zoom lens, 14 elements, 12.468 to 57.7799 mm, f/2.93525 to 4.17097. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d13, d23, d25, d27, d29
    1: (0.5, 24.8413, 2.7577, 7.6858, 11.9081, 1.0284),
    2: (13.4597, 7.3143, 3.6743, 8.1093, 22.0616, 1.03794),
    3: (33.4122, 0.2, 2.7577, 14.1751, 32.3364, 0.94789),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (19.9619, 8.16048e-05, 2.89057e-07, -1.08616e-08, 2.61262e-10, -2.55306e-12, 1.14365e-14),
    9: (0.0, 3.11163e-05, -2.19578e-07, -1.55407e-10, 1.05741e-11, 0.0, 0.0),
    15: (0.0, -2.34791e-05, -4.08367e-07, 2.79647e-09, -1.51738e-10, 1.81493e-12, -7.70176e-15),
    16: (0.0, 3.44835e-06, -3.80576e-07, -1.58733e-09, -3.09439e-11, 3.6184e-13, -2.3293e-16),
    22: (4.53865, -4.47754e-05, -9.96447e-07, 7.51677e-09, -2.8732e-10, 1.39416e-12, 0.0),
    23: (0.0, -4.90719e-06, -1.1306e-06, 1.19488e-08, -2.70152e-10, 1.15917e-12, 0.0),
    24: (0.0, 8.14258e-05, -2.77854e-06, 5.53028e-08, -4.7178e-10, 0.0, 0.0),
    25: (0.0, 8.29983e-05, -2.77231e-06, 5.52907e-08, -5.06872e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (124.2937, 1.5, 1.71736),  # 1
        (71.3908, 4.1383, 1.59349),
        (632.3539, 0.2, None),
        (52.3738, 4.057, 1.618),
        (161.147, d5, None),  # 5
        (126.6512, 0.9, 1.81139),
        (11.1591, 4.6313, None),
        (121.1668, 2.0, 1.61014),
        (62.4123, 5.315, None),
        (-12.9805, 0.75, 1.59282),  # 10
        (-24.0745, 0.2, None),
        (-669.4052, 1.9495, 1.92286),
        (-42.123, d13, None),
        (0.0, 2.3, None),
        (21.242, 3.459, 1.68108),  # 15
        (72.4661, 3.9078, None),
        (23.4935, 4.2, 1.6093),
        (-39.3545, 0.5, None),
        (183.9935, 0.7, 2.001),
        (11.4207, 4.8483, 1.497),  # 20
        (-117.6687, 0.4, None),
        (27.3443, 3.0887, 1.55332),
        (-56.7758, d23, None),
        (83.9082, 1.0, 1.80569),
        (19.6044, d25, None),  # 25
        (27.8283, 1.7239, 1.92286),
        (43.0085, d27, None),
        (0.0, 4.2, 1.5168),
        (0.0, d29, None),  # 29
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

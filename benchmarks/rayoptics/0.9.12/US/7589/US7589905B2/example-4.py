"""Wide-angle zoom lens, 14 elements, 20 to 24 mm, f/4.03 to f/4.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d21, d27
    1: (9.29, 6.57, 2.22, 52.77),
    2: (6.51, 5.38, 2.94, 56.02),
    3: (4.39, 3.79, 3.7, 58.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.689411, -6.16803e-06, -4.02365e-09, 3.58952e-12, -3.26135e-14),
    27: (0.0, 1.32233e-05, 1.07894e-08, 4.25477e-11, -4.99818e-14),
}  # fmt: skip


def rows(d7, d13, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (54.2893, 3.2, 1.80518),  # 1
        (26.7895, 6.31, None),
        (39.4065, 3.5, 1.58312),
        (16.6215, 9.84, None),
        (98.023, 7.28, 1.65411),  # 5
        (-45.6949, 1.8, 1.497),
        (20.8125, d7, None),
        (248.3695, 2.68, 1.69894),
        (-55.8964, 1.24, None),
        (-26.7992, 1.2, 1.60311),  # 10
        (112.2228, 0.2, None),
        (27.8581, 5.6, 1.56732),
        (-42.2473, d13, None),
        (0.0, 8.97, None),
        (-18.0203, 1.0, 1.8348),  # 15
        (-28.9891, 0.2, None),
        (21.0709, 3.23, 1.5927),
        (-77.2625, 0.2, None),
        (71.316, 1.0, 1.834),
        (13.7405, 6.9, 1.497),  # 20
        (-26.1837, d21, None),
        (-16.4391, 1.2, 1.834),
        (-1319.2816, 0.15, None),
        (80.3852, 8.37, 1.497),
        (-21.2473, 0.15, None),  # 25
        (-139.1281, 5.0, 1.58312),
        (-35.0542, d27, None),  # 27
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

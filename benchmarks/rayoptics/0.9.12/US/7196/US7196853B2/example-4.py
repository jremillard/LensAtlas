"""Zoom lens, 18 elements, 17.5 to 82.53 mm, f/4.23 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d14, d18, d21, d24, d26, d28, d32
    1: (1.77, 20.95, 0.35, 1.04, 5.22, 9.37, 4.5, 39.040458),
    2: (17.41, 9.0, 1.17, 4.91, 5.66, 4.96, 3.62, 48.316251),
    3: (31.85, 1.75, 1.09, 8.5, 7.8, 1.49, 1.06, 54.821176),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (5.52104, 1.46962e-05, -4.66433e-08, 5.04968e-11, 1.66734e-14),
    28: (0.121651, 1.08173e-06, 2.59213e-08, -2.40736e-10, 2.72993e-13),
}  # fmt: skip


def rows(d5, d14, d18, d21, d24, d26, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (148.518, 1.8, 1.84666),  # 1
        (51.813, 8.0, 1.772499),
        (9506.708, 0.12, None),
        (44.487, 4.9, 1.733997),
        (102.758, d5, None),  # 5
        (184.157, 0.05, 1.52421),
        (146.756, 1.2, 1.772499),
        (11.8, 6.15, None),
        (-45.108, 1.0, 1.772499),
        (25.122, 0.15, None),  # 10
        (19.729, 5.5, 1.740769),
        (-34.418, 0.45, None),
        (-26.585, 1.0, 1.696797),
        (-143.314, d14, None),
        (0.0, 1.5, None),  # 15
        (33.319, 0.8, 1.834807),
        (15.866, 3.0, 1.48749),
        (-65.808, d18, None),
        (27.123, 3.5, 1.48749),
        (-20.578, 1.0, 1.84666),  # 20
        (-27.671, d21, None),
        (-52.058, 2.0, 1.84666),
        (-17.339, 0.8, 1.72342),
        (85.236, d24, None),
        (-19.866, 1.2, 1.51633),  # 25
        (-42.697, d26, None),
        (448.765, 4.3, 1.583126),
        (-26.937, d28, None),
        (148.541, 5.6, 1.496999),
        (-23.052, 0.5, None),  # 30
        (-20.241, 1.5, 1.84666),
        (-36.595, d32, None),  # 32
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

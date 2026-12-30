"""Zoom lens, 14 elements, 5.15 to 122.4 mm, f/2.86 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d22, d25
    1: (0.98, 39.76, 8.04, 8.4),
    2: (44.53, 3.31, 17.93, 17.82),
    3: (49.59, 1.2, 37.16, 6.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.596143, 3.39451e-05, 4.33416e-07, 2.09148e-09, -7.03921e-12),
    23: (10.6032, -7.45081e-05, 4.32244e-07, -5.54578e-08, 8.44883e-10),
}  # fmt: skip


def rows(d6, d14, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (83.4, 1.85, 1.842),  # 1
        (42.611, 0.64, 1.63555),
        (48.51, 5.0, 1.497),
        (2752.829, 0.1, None),
        (44.458, 4.0, 1.6968),  # 5
        (152.332, d6, None),
        (46.077, 1.2, 1.883),
        (9.519, 3.32, None),
        (40.035, 1.05, 1.883),
        (16.387, 3.26, None),  # 10
        (-28.04, 0.8, 1.7725),
        (6103.356, 0.1, None),
        (24.399, 2.3, 1.92286),
        (1114.216, d14, None),
        (0.0, 0.55, None),  # 15
        (9.29, 3.14, 1.8061),
        (16.625, 0.71, None),
        (11.055, 1.05, 1.84666),
        (8.556, 0.59, None),
        (16.393, 0.5, 2.0033),  # 20
        (6.482, 2.71, 1.65844),
        (-49.021, d22, None),
        (26.889, 2.73, 1.6779),
        (-28.503, 0.6, 1.69895),
        (-15317.304, d25, None),  # 25
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),  # 27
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

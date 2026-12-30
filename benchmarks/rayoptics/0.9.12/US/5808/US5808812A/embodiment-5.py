"""Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.94933, 7.020862),
    2: (8.17692, 28.123042),
    3: (2.7119, 61.992799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1622, -0.0001409, 2.0682e-08, 1.5115e-09, -1.831e-12),
    4: (0.0, -0.00010563, 4.4081e-07, 0.0, 0.0),
    9: (0.0, 3.8031e-05, 2.5861e-07, 4.2503e-10, 4.2809e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (218.6092, 1.5, 1.717),  # 1
        (83.7186, 0.4281, None),
        (47.3604, 2.0, 1.49241),
        (37.8779, 5.4639, None),
        (36.5431, 2.3818, 1.78472),  # 5
        (18.6773, 7.6635, 1.5725),
        (-20.3218, 1.0, None),
        (0.0, d8, None),
        (-238.1067, 3.6, 1.60342),
        (-37.3898, 4.7899, None),  # 10
        (-11.5102, 1.6, 1.64),
        (-180.3267, d12, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

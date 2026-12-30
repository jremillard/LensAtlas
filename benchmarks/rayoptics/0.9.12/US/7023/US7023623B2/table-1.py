"""Zoom lens, 7 elements, 5.815 to 17.416 mm, f/2.8 to 5.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (14.738, 3.992, 2.812, 1.130343),
    2: (6.884, 10.664, 1.508, 1.113052),
    3: (1.3, 18.939, 1.304, 1.095567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.796896, 1.25832e-06, 1.19237e-06, -5.76048e-08, 1.06614e-09),
    6: (-0.144654, -0.000220926, -4.46557e-06, 1.48953e-07, -1.17063e-08),
    14: (0.0, 0.000169331, -1.68788e-05, 6.28843e-07, -8.52576e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (220.428, 1.5, 1.75016),  # 1
        (5.89, 2.999, None),
        (12.359, 1.63, 1.84666),
        (31.007, d4, None),
        (0.0, 0.9, None),  # 5
        (6.43, 1.68, 1.80431),
        (130.545, 0.237, None),
        (10.586, 1.7, 1.62299),
        (-96.073, 0.7, 1.84666),
        (4.534, 0.688, None),  # 10
        (49.92, 1.2, 1.8061),
        (-23.629, d12, None),
        (14.222, 1.9, 1.51459),
        (-38.157, d14, None),
        (0.0, 2.3, 1.5168),  # 15
        (0.0, d16, None),  # 16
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

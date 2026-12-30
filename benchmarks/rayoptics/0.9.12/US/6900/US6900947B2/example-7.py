"""Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.856, 4.396, 0.695, 1.213118),
    2: (5.036, 7.331, 0.958, 1.208347),
    3: (1.5, 13.34, 0.528, 1.18415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.74797, 0.00070604, 1.279e-05, 7.4823e-07, -2.6178e-08),
    6: (0.1462, -0.00080387, 6.3344e-06, -1.1753e-05, 1.5469e-06),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.994, 0.8, 1.8042),  # 1
        (3.472, 1.546, None),
        (5.85, 1.626, 1.84666),
        (10.302, d4, None),
        (0.0, 0.1, None),  # 5
        (5.145, 1.264, 1.8042),
        (-10.464, 1.169, 1.48749),
        (-7.576, 0.8, 1.7552),
        (4.564, 0.541, None),
        (18.2, 1.063, 1.8042),  # 10
        (-10.526, d11, None),
        (8.998, 1.244, 1.618),
        (129.377, d13, None),
        (0.0, 1.7, 1.5168),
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

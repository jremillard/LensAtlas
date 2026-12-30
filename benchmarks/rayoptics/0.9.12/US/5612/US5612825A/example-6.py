"""Zoom lens, 10 elements, 1 to 7.6 mm, f/1.65 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d20
    1: (0.11, 2.01, 1.1, 0.9464617),
    2: (1.23, 0.89, 0.4, 1.646473),
    3: (1.89, 0.23, 1.1, 0.9695237),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.376999, -0.0450493, 0.124163, -1.11932),
    12: (-0.784385, -0.0421002, 0.0117879, -0.00443213),
}  # fmt: skip


def rows(d5, d10, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (5.426, 0.142, 1.80518),  # 1
        (2.61, 0.657, 1.60311),
        (-29.433, 0.021, None),
        (2.307, 0.485, 1.63854),
        (7.08, d5, None),  # 5
        (3.366, 0.071, 1.883),
        (0.786, 0.387, None),
        (-0.932, 0.071, 1.63854),
        (1.293, 0.271, 1.84666),
        (-7.541, d10, None),  # 10
        (0.0, 0.2, None),
        (2.096, 0.614, 1.51633),
        (-3.235, d13, None),
        (4.27, 0.085, 1.84666),
        (1.546, 0.5, 1.48749),  # 15
        (-3.407, 0.021, None),
        (4.588, 0.257, 1.48749),
        (-9.046, 0.714, None),
        (0.0, 0.721, 1.51633),
        (0.0, d20, None),  # 20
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

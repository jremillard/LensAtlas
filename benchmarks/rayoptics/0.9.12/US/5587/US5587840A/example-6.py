"""Zoom lens, 7 elements, 28.99 to 81.9 mm, f/4.95 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d15
    1: (0.5, 3.68, 10.88, 6.758139),
    2: (8.55, 11.49, 4.97, 26.650454),
    3: (13.27, 15.27, 3.0, 38.958489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.16765, 1.2251e-05, 4.52854e-07, -1.8723e-09, -1.7697e-13),
    14: (-0.604346, 0.000117531, 2.17127e-07, -3.18452e-09, 1.17026e-11),
}  # fmt: skip


def rows(d4, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (225.529, 3.5, 1.48749),  # 1
        (-32.259, 0.1, None),
        (-32.785, 1.2, 1.846659),
        (-181.475, d4, None),
        (15.377, 2.11, 1.728249),  # 5
        (27.777, 2.63, None),
        (0.0, d7, None),
        (-9.906, 1.0, 1.834),
        (-23.415, 0.1, None),
        (54.73, 3.64, 1.48749),  # 10
        (-13.454, 0.1, None),
        (189.135, 3.26, 1.583126),
        (-16.324, d13, None),
        (-10.255, 2.0, 1.66532),
        (-2382.928, d15, None),  # 15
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

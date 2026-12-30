"""Zoom lens, 11 elements, 36 to 160 mm, f/5 to 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (0.64, 5.3, 10.93, 7.824842),
    2: (4.09, 5.01, 7.08, 21.128988),
    3: (18.31, 5.58, 0.6, 69.659871),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.09132e-05, -7.66674e-07, 1.11392e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-22.731, 0.9, 1.84666),  # 1
        (-30.542, 0.12, None),
        (38.683, 2.2, 1.48749),
        (-38.683, d4, None),
        (-28.718, 0.7, 1.804),  # 5
        (173.812, 1.23, None),
        (1049.508, 1.4, 1.84666),
        (-36.308, 0.7, None),
        (0.0, d9, None),
        (-12.156, 0.8, 1.743198),  # 10
        (-23.572, 1.78, None),
        (-42.639, 2.05, 1.48749),
        (-11.663, 0.18, None),
        (23.517, 0.8, 1.84666),
        (14.853, 4.2, 1.48749),  # 15
        (-27.051, d16, None),
        (-34.897, 2.6, 1.84666),
        (-16.651, 0.91, None),
        (-16.939, 1.1, 1.772499),
        (192.888, 3.74, None),  # 20
        (-16.855, 1.2, 1.772499),
        (-76.582, d22, None),  # 22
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

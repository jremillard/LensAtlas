"""Zoom lens, 7 elements, 17.8 to 49 mm, f/3.56 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.89  # no value depends on it

POSITIONS = {  # d6, d15
    1: (43.65, 29.76),
    2: (23.0, 38.52),
    3: (3.9, 60.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.06, 3.22194e-05, -7.98024e-08, 8.51384e-11),
    4: (-0.434, 2.55987e-05, -9.40307e-08, -2.87017e-10),
    15: (-0.326, 6.52226e-05, 2.2066e-07, 2.99119e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (52.69, 1.96, 1.72916),  # 1
        (16.291, 4.21, None),
        (57.893, 2.4, 1.52542),
        (18.535, 5.17, None),
        (23.233, 3.7, 1.68893),  # 5
        (51.199, d6, None),
        (0.0, 1.0, None),
        (20.927, 4.0, 1.65844),
        (290.639, 4.74, None),
        (-34.47, 2.22, 1.76182),  # 10
        (102.805, 0.5, None),
        (23.295, 3.88, 1.48749),
        (-30.741, 4.24, None),
        (-32.563, 2.5, 1.52542),
        (-49.27, d15, None),  # 15
        (0.0, 0.62, 1.51633),
        (0.0, 1.21, None),
        (0.0, 0.45, 1.542),
        (0.0, 2.8, 1.54424),
        (0.0, 0.15, None),  # 20
        (0.0, 0.76, 1.5231),
        (0.0, 1.06, None),  # 22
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

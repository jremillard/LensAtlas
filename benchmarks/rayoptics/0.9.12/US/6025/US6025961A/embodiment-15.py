"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.69 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (15.788, 1.5, 2.358497),
    2: (6.277, 3.295, 2.359009),
    3: (0.8, 6.397, 2.358926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00045841, -3.4353e-06, 0.0, 0.0),
    3: (0.0, -0.00079613, 6.6261e-06, 5.273e-07, 3.5286e-08),
    4: (0.0, -0.0010761, -4.3454e-06, 0.0, 0.0),
    6: (0.0, -0.00045612, 0.00015775, -4.6602e-05, 5.0987e-06),
    8: (0.0, 0.00233, 1.2776e-05, 5.4254e-05, -4.5904e-06),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (28.624, 1.5, 1.7725),  # 1
        (4.132, 2.32, None),
        (9.489, 1.0, 1.84666),
        (18.045, d4, None),
        (0.0, 0.2, None),  # 5
        (4.63, 4.63, 1.67003),
        (-3.855, 2.52, 1.84666),
        (-21.229, d8, None),
        (0.0, 2.85, 1.54426),
        (0.0, d10, None),  # 10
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

"""Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (13.42, 8.538273),
    2: (7.47, 29.30743),
    3: (3.8, 63.4568),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.904722, 1.1846e-05, -2.34679e-08, -9.14164e-10, 5.69014e-11),
    9: (-171.9884, 2.85123e-05, 4.39322e-07, 9.72057e-09, -4.29254e-11),
    10: (-0.278111, 1.00929e-05, 4.48822e-08, -4.73245e-09, 1.07031e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.697, 2.43, 1.54814),  # 1
        (91.824, 1.48, None),
        (-17.979, 1.5, 1.883),
        (82.965, 1.21, None),
        (38.308, 3.43, 1.49831),  # 5
        (-26.287, 1.06, None),
        (47.224, 3.14, 1.497),
        (-17.474, d8, None),
        (-68.836, 3.82, 1.54072),
        (-16.286, 1.56, None),  # 10
        (-12.227, 1.5, 1.755),
        (-30.337, 2.64, None),
        (-12.26, 1.5, 1.497),
        (-78.656, d14, None),  # 14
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

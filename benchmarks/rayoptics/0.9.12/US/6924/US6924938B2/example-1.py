"""Zoom lens, 11 elements, 5.902 to 17.707 mm, f/3.37 to 4.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 7.68, 7.877, 0.999501),
    2: (2.377, 2.188, 13.362, 0.999447),
    3: (12.868, 1.002, 14.538, 0.99917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.73185, 0.000143332, -3.9666e-06, 1.1338e-07, -1.45326e-09),
    12: (-3.57231, -0.000564058, -1.78799e-05, 2.2616e-06, -2.09146e-07),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (52.282, 1.0, 1.84666),  # 1
        (28.671, 2.898, 1.48749),
        (174.021, 0.1, None),
        (24.552, 2.568, 1.72916),
        (99.447, d5, None),  # 5
        (17.989, 0.8, 1.883),
        (4.91, 4.778, None),
        (-9.828, 0.8, 1.58313),
        (7.598, 1.483, 1.80518),
        (1630.729, d10, None),  # 10
        (0.0, 0.1, None),
        (10.68, 3.012, 1.5168),
        (-8.429, 1.837, None),
        (41.562, 0.8, 1.84666),
        (13.393, 2.091, 1.7495),  # 15
        (-3.828, 0.8, 1.68893),
        (5.954, 0.991, None),
        (8.271, 2.061, 1.497),
        (-13.509, d19, None),
        (0.0, 1.98, 1.5168),  # 20
        (0.0, d21, None),  # 21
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

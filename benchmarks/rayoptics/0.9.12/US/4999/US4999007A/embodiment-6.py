"""Zoom lens, 4 elements, 7 to 14 mm, f/2.2 to 3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.35  # no value depends on it

POSITIONS = {  # d2, d3, d5, d8
    1: (23.773, 0.8, 0.8, 14.72243),
    2: (16.768, 0.8, 6.698, 14.72247),
    3: (12.098, 0.8, 14.562, 14.72251),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00014121, 1.0111e-06, 1.346e-08),
    5: (0.0, 3.6912e-05, 1.5117e-07, -1.7931e-08),
    8: (0.0, -8.5254e-05, 6.9883e-06, -2.472e-07),
}  # fmt: skip


def rows(d2, d3, d5, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (23.6096, 1.2, 1.49216),  # 1
        (5.75, d2, None),
        (0.0, d3, None),
        (22.0057, 2.8, 1.49216),
        (-14.1089, d5, None),  # 5
        (39.1457, 4.8, 1.51633),
        (-6.35, 1.2, 1.78472),
        (-14.0783, d8, None),  # 8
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

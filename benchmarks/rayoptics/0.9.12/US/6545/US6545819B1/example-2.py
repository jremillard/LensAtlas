"""Zoom lens, 8 elements, 1 to 2.54 mm, f/2.89 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (2.04, 1.69, 0.26, 0.044203),
    2: (0.77, 2.69, 0.21, 0.044019),
    3: (0.25, 3.68, 0.16, 0.059727),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0392457, 0.0176441, -0.17921, 0.323743, -0.257814),
    8: (0.0, -0.0452188, -0.00737087, 0.0, 0.0, 0.0),
    15: (0.0, -0.106457, 0.232651, -1.16441, 2.17741, -1.56135),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (7.492, 0.21, 1.6747),  # 1
        (1.121, 0.3, None),
        (-7.375, 0.13, 1.72),
        (3.048, 0.19, None),
        (2.496, 0.27, 1.84666),  # 5
        (13.429, d6, None),
        (0.0, 0.0, None),
        (1.142, 0.32, 1.6935),
        (-21.428, 0.03, None),
        (-3.947, 0.22, 1.517417),  # 10
        (1.061, 0.08, None),
        (2.86, 0.08, 1.84666),
        (1.004, 0.32, 1.772499),
        (-2.683, d14, None),
        (2.498, 0.29, 1.58313),  # 15
        (-31.782, d16, None),
        (0.0, 0.43, 1.54427),
        (0.0, d18, None),  # 18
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

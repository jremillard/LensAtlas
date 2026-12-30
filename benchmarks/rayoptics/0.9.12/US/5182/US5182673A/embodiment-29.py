"""Zoom lens, 10 elements, 36.001 to 102.007 mm, f/2.57 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (23.036, 7.088655),
    2: (9.087, 16.92222),
    3: (0.8, 33.47105),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.675311, -8.87604e-06, -3.26562e-08, -3.69942e-12, 1.36526e-13),
    17: (-0.35457, -6.79994e-07, 6.19477e-08, -6.53467e-10, 2.16957e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-64.938, 1.0, 1.835),  # 1
        (34.765, 1.129, None),
        (37.002, 4.157, 1.84666),
        (185.059, d4, None),
        (21.633, 7.653, 1.57845),  # 5
        (-344.323, 0.1, None),
        (26.543, 5.563, 1.60801),
        (-26.746, 0.8, 1.7725),
        (610.086, 0.374, None),
        (-772.511, 1.0, 1.84666),  # 10
        (16.7, 7.858, 1.51728),
        (-34.806, 1.0, None),
        (0.0, 11.826, None),
        (-56.799, 6.51, 1.84666),
        (-12.097, 1.0, 1.883),  # 15
        (-58.249, 4.84, None),
        (-13.117, 1.0, 1.755),
        (-34.901, d18, None),  # 18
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

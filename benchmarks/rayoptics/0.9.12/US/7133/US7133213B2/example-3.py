"""Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.7 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.42, 14.72, 1.04, 12.7, 38.515495),
    2: (15.95, 7.29, 7.02, 6.72, 44.495725),
    3: (30.2, 2.36, 12.17, 1.57, 49.645061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8114, 2.9188e-05, -7.1082e-08, 1.3891e-10, 1.3642e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (110.1817, 1.8, 1.84666),  # 1
        (59.546, 6.2, 1.6516),
        (852.0459, 0.1, None),
        (41.1615, 4.8, 1.713),
        (80.97, d5, None),  # 5
        (88.1502, 0.05, 1.55389),
        (57.9329, 1.2, 1.804),
        (10.9809, 5.45, None),
        (-33.5744, 0.8, 1.804),
        (33.4124, 0.2, None),  # 10
        (25.471, 4.4, 1.84666),
        (-48.5255, 2.0, None),
        (-16.8318, 0.9, 1.804),
        (-22.7161, d14, None),
        (104.5443, 1.0, 1.84666),  # 15
        (27.9277, 2.8, 1.49782),
        (-31.4669, 0.1, None),
        (22.0926, 2.7, 1.48749),
        (-112.7613, d19, None),
        (-103.5999, 2.6, 1.84666),  # 20
        (-20.1869, 0.25, None),
        (-18.0994, 1.0, 1.83481),
        (67.0711, d23, None),
        (-548.6588, 4.2, 1.49782),
        (-19.5753, 0.1, None),  # 25
        (55.4155, 4.0, 1.49782),
        (-40.0896, 1.3, None),
        (-22.7796, 1.1, 1.80518),
        (-45.7948, d29, None),  # 29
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

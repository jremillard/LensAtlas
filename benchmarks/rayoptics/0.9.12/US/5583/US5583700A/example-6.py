"""Zoom lens, 21 elements, 10 to 110 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (0.88, 48.74, 1.5, 8.523082),
    2: (14.97, 32.27, 3.88, 8.515499),
    3: (30.4, 13.86, 6.86, 8.517085),
    4: (39.26, 4.67, 7.19, 8.516394),
    5: (45.08, 2.66, 3.38, 8.509759),
}

ASPHERES = {  # surface: K, A8, A10
    13: (0.0, -4.468e-10, 1.526e-12),
}  # fmt: skip


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (924.81, 2.5, 1.81265),  # 1
        (95.22, 6.84, None),
        (4394.05, 7.12, 1.43496),
        (-120.99, 0.15, None),
        (84.76, 14.01, 1.49845),  # 5
        (-139.82, 0.15, None),
        (51.07, 7.78, 1.69979),
        (105.33, d8, None),
        (91.51, 1.0, 1.88814),
        (18.15, 3.48, None),  # 10
        (-84.71, 0.8, 1.80811),
        (163.6, 3.21, None),
        (-17.68, 0.8, 1.77621),
        (33.42, 5.17, 1.85501),
        (-38.4, d15, None),  # 15
        (-30.83, 0.9, 1.77621),
        (50.41, 3.99, 1.85501),
        (-664.04, d18, None),
        (0.0, 1.79, None),
        (-696.1, 5.33, 1.72794),  # 20
        (-38.24, 0.1, None),
        (92.97, 8.04, 1.50014),
        (-31.74, 1.4, 1.88814),
        (-93.14, 0.1, None),
        (40.2, 11.25, 1.51356),  # 25
        (-33.88, 1.5, 1.80811),
        (177.49, 13.31, None),
        (390.8, 7.79, 1.48915),
        (-41.4, 0.15, None),
        (75.89, 1.5, 1.83932),  # 30
        (24.77, 8.9, 1.48915),
        (-555.75, 0.15, None),
        (158.45, 6.98, 1.51314),
        (-40.43, 1.4, 1.83932),
        (-308.63, 0.15, None),  # 35
        (51.08, 6.78, 1.48915),
        (-86.52, 3.4, None),
        (0.0, 55.5, 1.51825),
        (0.0, d39, None),  # 39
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

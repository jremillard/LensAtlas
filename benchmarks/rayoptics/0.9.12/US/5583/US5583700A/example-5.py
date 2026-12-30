"""Zoom lens, 21 elements, 9.5 to 104.5 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (0.65, 36.57, 7.5, 8.244597),
    2: (13.27, 21.99, 9.47, 8.245874),
    3: (26.56, 7.17, 10.99, 8.249591),
    4: (35.31, 0.82, 8.6, 8.244591),
    5: (40.29, 3.2, 1.24, 8.233275),
}

ASPHERES = {  # surface: K, A8, A10
    15: (0.0, 3.246e-11, -1.102e-13),
}  # fmt: skip


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (909.5, 2.5, 1.81265),  # 1
        (100.71, 4.08, None),
        (195.83, 9.04, 1.43496),
        (-155.81, 0.15, None),
        (79.12, 11.26, 1.49845),  # 5
        (-212.24, 0.15, None),
        (51.91, 7.11, 1.69979),
        (118.0, d8, None),
        (96.71, 1.0, 1.88814),
        (22.19, 3.86, None),  # 10
        (-126.84, 0.8, 1.80811),
        (59.53, 4.48, None),
        (-19.14, 0.8, 1.77621),
        (69.53, 4.23, 1.85501),
        (-31.96, d15, None),  # 15
        (-30.49, 0.9, 1.77621),
        (40.95, 3.54, 1.81265),
        (-665.19, d18, None),
        (0.0, 1.99, None),
        (178.66, 5.35, 1.72794),  # 20
        (-31.0, 0.1, None),
        (69.61, 6.43, 1.50014),
        (-25.03, 1.4, 1.88814),
        (-358.92, 0.1, None),
        (50.13, 7.4, 1.51356),  # 25
        (-24.35, 1.5, 1.80811),
        (80.52, 20.29, None),
        (195.02, 7.98, 1.48915),
        (-34.86, 0.15, None),
        (-11249.89, 1.5, 1.83932),  # 30
        (36.13, 6.95, 1.48915),
        (-140.23, 0.15, None),
        (307.31, 6.18, 1.51314),
        (-39.2, 1.4, 1.83932),
        (-61.91, 0.15, None),  # 35
        (50.12, 5.76, 1.48915),
        (-162.77, 3.4, None),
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

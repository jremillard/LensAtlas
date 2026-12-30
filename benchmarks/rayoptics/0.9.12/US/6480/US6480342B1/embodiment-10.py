"""Zoom lens, 6 elements, 39.32 to 125.595 mm, f/4.86 to 12.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (14.17, 9.85),
    2: (6.34, 37.79),
    3: (1.86, 88.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (72.859, 3.22274e-05, 4.62585e-07, -4.86977e-08, 1.82364e-09, -3.17805e-11),
    7: (-83.787, 4.51047e-05, 1.68665e-07, 8.48532e-09, -9.3458e-11, 3.41451e-13),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (689.141, 1.5, 1.8061),  # 1
        (57.969, 5.71, None),
        (81.167, 1.59, 1.6727),
        (25.787, 4.74, 1.56384),
        (-13.975, 1.0, None),  # 5
        (0.0, d6, None),
        (-84.149, 2.0, 1.52542),
        (-236.129, 0.39, None),
        (-1331.61, 3.25, 1.58144),
        (-41.906, 4.04, None),  # 10
        (-11.038, 1.55, 1.72916),
        (-47.95, d12, None),  # 12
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

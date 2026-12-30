"""Zoom lens, 20 elements, 10 to 170 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d38
    1: (3.05, 127.65, 1.5, 10.01185),
    2: (35.62, 91.55, 5.03, 10.01527),
    3: (78.99, 40.9, 12.31, 10.01324),
    4: (102.48, 12.83, 16.9, 10.01384),
    5: (114.78, 2.5, 14.92, 10.03034),
}

ASPHERES = {  # surface: K, A8, A10
    12: (0.0, 1.358e-10, -5.379e-13),
}  # fmt: skip


def rows(d8, d15, d18, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (484.44, 2.5, 1.81265),  # 1
        (147.75, 14.45, None),
        (-284.94, 5.49, 1.43496),
        (-174.1, 0.15, None),
        (143.58, 15.68, 1.49845),  # 5
        (-272.35, 0.15, None),
        (107.99, 7.87, 1.69979),
        (225.28, d8, None),
        (46.5, 1.0, 1.88814),
        (21.8, 5.52, None),  # 10
        (-206.83, 0.8, 1.80811),
        (1041.43, 4.27, None),
        (-26.41, 0.8, 1.77621),
        (23.95, 6.33, 1.85501),
        (-115.31, d15, None),  # 15
        (-46.57, 0.9, 1.77621),
        (47.89, 6.6, 1.81265),
        (-889.82, d18, None),
        (0.0, 1.8, None),
        (-456.22, 5.84, 1.72794),  # 20
        (-59.95, 0.1, None),
        (49.94, 13.82, 1.50014),
        (-47.13, 1.4, 1.88814),
        (-165.82, 0.1, None),
        (104.16, 3.19, 1.48915),  # 25
        (107.98, 20.1, None),
        (46.24, 11.11, 1.48915),
        (-99.66, 0.15, None),
        (-492.26, 1.5, 1.83932),
        (30.11, 11.26, 1.48915),  # 30
        (-75.31, 0.15, None),
        (45.44, 9.53, 1.51314),
        (-41.24, 1.4, 1.83932),
        (108.59, 0.15, None),
        (47.95, 5.03, 1.48915),  # 35
        (163.61, 3.4, None),
        (0.0, 55.5, 1.51825),
        (0.0, d38, None),  # 38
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

"""Zoom lens, 20 elements, 10 to 250 mm, f/1.8 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d38
    1: (0.86, 132.55, 2.0, 9.688806),
    2: (34.56, 95.54, 5.31, 9.730502),
    3: (70.11, 54.85, 10.45, 9.781439),
    4: (116.59, 3.2, 15.62, 9.717552),
    5: (122.19, 2.36, 10.85, 9.561797),
}

ASPHERES = {  # surface: K, A6, A8
    12: (0.0, -2.723e-08, 1.812e-10),
}  # fmt: skip


def rows(d8, d15, d18, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (242.57, 2.5, 1.81265),  # 1
        (126.54, 10.14, None),
        (852.19, 7.62, 1.43496),
        (-341.4, 0.15, None),
        (119.29, 17.31, 1.49845),  # 5
        (-346.13, 0.15, None),
        (82.75, 4.95, 1.69979),
        (98.9, d8, None),
        (51.58, 1.09, 1.88814),
        (20.17, 5.39, None),  # 10
        (-904.89, 0.8, 1.80811),
        (-1554.33, 3.86, None),
        (-24.45, 0.8, 1.77621),
        (22.22, 7.26, 1.85501),
        (-90.83, d15, None),  # 15
        (-43.28, 0.9, 1.77621),
        (48.32, 6.97, 1.81265),
        (-468.63, d18, None),
        (0.0, 1.79, None),
        (-348.81, 5.71, 1.72794),  # 20
        (-63.07, 0.1, None),
        (48.36, 15.58, 1.50014),
        (-45.84, 1.4, 1.88814),
        (-112.26, 0.1, None),
        (105.29, 3.16, 1.48915),  # 25
        (107.59, 12.47, None),
        (48.21, 11.35, 1.48915),
        (-85.93, 0.15, None),
        (-157.51, 1.5, 1.83932),
        (30.02, 11.53, 1.48915),  # 30
        (-70.68, 0.15, None),
        (41.98, 9.93, 1.51314),
        (-41.0, 1.4, 1.83932),
        (121.61, 0.15, None),
        (43.59, 4.91, 1.48915),  # 35
        (92.49, 3.4, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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

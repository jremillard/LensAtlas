"""Zoom lens, 24 elements, 10 to 440 mm, f/1.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 27
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d16, d26, d45
    1: (4.19, 120.0, 58.01, 3.3, 10.444403),
    2: (46.19, 78.0, 52.96, 8.36, 10.440454),
    3: (94.19, 30.0, 38.83, 22.49, 10.438387),
    4: (117.69, 6.5, 15.15, 46.17, 10.429158),
    5: (123.2, 1.0, 1.06, 60.26, 10.369591),
}


def rows(d8, d15, d16, d26, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (324.958, 5.5, 1.76168),  # 1
        (177.107, 0.7, None),
        (175.374, 22.26, 1.43496),
        (-850.247, 0.3, None),
        (192.777, 17.69, 1.43496),  # 5
        (-1915.564, 0.3, None),
        (126.416, 11.75, 1.49845),
        (238.209, d8, None),
        (-3765.0, 2.0, 1.82017),
        (52.963, 4.41, None),  # 10
        (-379.386, 1.8, 1.77621),
        (48.88, 6.7, None),
        (-67.492, 1.8, 1.77621),
        (44.337, 7.69, 1.93306),
        (-488.583, d15, None),  # 15
        (0.0, d16, None),
        (226.274, 8.27, 1.49845),
        (-115.326, 0.3, None),
        (191.88, 2.5, 1.67766),
        (66.501, 13.2, 1.59143),  # 20
        (-150.1, 0.2, None),
        (134.351, 11.82, 1.62032),
        (-81.888, 2.5, 1.85501),
        (-273.984, 0.2, None),
        (95.09, 6.0, 1.49845),  # 25
        (270.414, d26, None),
        (0.0, 3.15, None),
        (-54.007, 1.8, 1.79013),
        (27.869, 4.48, 1.81265),
        (100.309, 5.99, None),  # 30
        (-32.6, 1.6, 1.73234),
        (37.954, 9.84, 1.59911),
        (-26.597, 37.81, None),
        (-167.219, 6.03, 1.48915),
        (-31.752, 0.2, None),  # 35
        (-49.083, 2.2, 1.79013),
        (37.46, 7.22, 1.50349),
        (-78.716, 1.1, None),
        (97.776, 8.5, 1.55099),
        (-28.636, 2.2, 1.81265),  # 40
        (-72.106, 0.2, None),
        (66.351, 6.2, 1.51977),
        (-72.752, 5.0, None),
        (0.0, 50.0, 1.51825),
        (0.0, d45, None),  # 45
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

"""Zoom lens, 22 elements, 60.2 to 122 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d26, d40, d42
    1: (2.55, 36.46166, 1.0, 39.87731),
    2: (10.3841, 21.33113, 8.29644, 39.83168),
    3: (17.84915, 2.153, 20.00951, 39.80673),
}


def rows(d17, d26, d40, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (124.00989, 3.6, 1.48915),  # 1
        (97.91684, 11.521779, None),
        (174.82077, 2.87, 1.69417),
        (58.50774, 2.07, None),
        (57.78757, 2.78, 1.8565),  # 5
        (41.43454, 8.07, 1.85504),
        (92.86536, 6.07, None),
        (-134.67041, 2.3, 1.80642),
        (62.4663, 7.25, 1.81265),
        (292.63351, 1.77, None),  # 10
        (152.45084, 6.85, 1.83945),
        (-310.50003, 0.2, None),
        (185.61521, 2.07, 1.81265),
        (44.7277, 15.5, 1.69401),
        (-134.85578, 0.15, None),  # 15
        (77.87823, 6.2, 1.62033),
        (268.46425, d17, None),
        (0.0, 1.27, None),
        (-228.28379, 2.07, 1.80642),
        (55.00841, 8.777, None),  # 20
        (-58.77152, 2.02, 1.6052),
        (62.16295, 8.87, 1.85504),
        (-84.66376, 1.5, None),
        (-64.96424, 2.0, 1.74341),
        (-426.3718, 0.140534, None),  # 25
        (0.0, d26, None),
        (0.0, 1.8, None),
        (-2051.3277, 5.77, 1.62247),
        (-94.8314, 0.18, None),
        (98.32415, 12.57, 1.49845),  # 30
        (-52.97465, 2.19, 1.80642),
        (-229.41721, 0.185, None),
        (44.00661, 10.67, 1.49845),
        (-781.335, 25.647, None),
        (317.54697, 2.27, 1.72733),  # 35
        (41.1892, 9.57, None),
        (76.84985, 4.9, 1.8565),
        (-270.68849, 3.89, None),
        (-29.43401, 1.8, 1.82017),
        (-38.87067, d40, None),  # 40
        (397.37249, 2.25, 1.48915),
        (-757.85293, d42, None),  # 42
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
print(json.dumps(out))

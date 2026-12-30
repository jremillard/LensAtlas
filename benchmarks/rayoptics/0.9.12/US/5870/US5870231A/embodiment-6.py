"""Zoom lens, 12 elements, 9.114 to 71.949 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 37.858, 4.36, 14.908355),
    2: (23.6392, 15.7186, 1.6631, 17.606162),
    3: (37.858, 1.5, 5.7098, 13.55708),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (85.967, 2.0, 1.81264),  # 1
        (48.7508, 7.1493, 1.57098),
        (-499.7847, 0.1, None),
        (43.3093, 4.9822, 1.59446),
        (149.3725, d5, None),  # 5
        (417.8876, 1.2, 1.73234),
        (13.0492, 5.137, None),
        (-24.5041, 1.2, 1.50558),
        (52.8681, 0.15, None),
        (25.8541, 4.3158, 1.84281),  # 10
        (80.7541, d11, None),
        (0.0, 1.0, None),
        (46.3648, 10.3139, 1.82017),
        (-80.7457, 6.6521, None),
        (-13.5421, 1.5, 1.59667),  # 15
        (60.8714, 0.15, None),
        (31.8959, 8.033, 1.49845),
        (-18.0958, d18, None),
        (75.8589, 2.5, 1.57098),
        (-47.3959, 0.15, None),  # 20
        (32.7892, 2.5, 1.57098),
        (-65.0876, 1.4258, None),
        (-23.7784, 1.5, 1.65258),
        (-47.6853, 2.0, None),
        (0.0, 5.0, 1.51825),  # 25
        (0.0, d26, None),  # 26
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

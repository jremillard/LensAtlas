"""Studio camera lens, narrow angle, 10 elements, 55.474 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d18
    1: (32.73552, 0.508, 24.19604),
    2: (28.067, 1.0922, 28.2575),
}


def rows(d11, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (6192.02724, 7.62, 1.487),  # 1
        (196.62394, 13.30706, None),
        (-52.58308, 5.842, 1.785),
        (1018.83972, 8.73252, None),
        (-162.5092, 12.52982, 1.75),  # 5
        (-55.47614, 0.508, None),
        (63.58382, 15.748, 1.682),
        (693.12282, 21.6408, None),
        (53.89626, 10.668, 1.517),
        (25.16632, 64.28232, None),  # 10
        (0.0, d11, None),
        (143.75892, 8.255, 1.755),
        (49.07026, 5.02412, None),
        (-270.16202, 9.95426, 1.517),
        (-23.59914, 3.81, 1.699),  # 15
        (-44.54398, d16, None),
        (99.822, 8.89, 1.613),
        (-55.83936, d18, None),
        (0.0, 65.786, 1.517),
        (0.0, 0.0, None),  # 20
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
print(json.dumps(out))

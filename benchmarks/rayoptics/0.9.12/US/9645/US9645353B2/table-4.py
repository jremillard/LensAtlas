"""Telephoto lens, 13 elements, 86.875 mm, f/1.836. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (75.0788, 5.559, 1.95375),  # 1
    (1114.9797, 2.071, None),
    (52.3164, 6.622, 1.437),
    (-421.8613, 1.5, 1.834),
    (126.5094, 2.901, None),  # 5
    (-1536.7588, 1.5, 1.57099),
    (40.4021, 9.372, None),
    (38.2662, 5.06, 1.881),
    (166.6929, 0.2, None),
    (106.0353, 1.3, 1.71736),  # 10
    (23.6191, 7.608, 1.497),
    (-4637.3482, 1.5, None),
    (172.3503, 1.2, 1.62004),
    (27.8605, 5.261, None),
    (0.0, 4.5, None),  # 15
    (65.8975, 2.8, 1.83481),
    (-91477.3712, 0.5, None),
    (4137.3176, 1.0, 1.62004),
    (60.5074, 5.324, None),
    (-31.692, 1.0, 1.71736),  # 20
    (78.8054, 8.006, 1.95375),
    (-44.9277, 0.2, None),
    (595.3414, 5.0, 1.95375),
    (-111.2031, 40.97, None),
    (0.0, 2.0, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

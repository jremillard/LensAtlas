"""Camera lens, 9 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (603.962, 9.62, 1.51633),  # 1
    (6980.549, 0.431, None),
    (124.651, 5.393, 1.834),
    (52.228, 10.828, None),
    (102.958, 4.745, 1.6968),  # 5
    (49.253, 11.842, None),
    (221.177, 4.314, 1.6968),
    (62.62, 8.412, None),
    (129.42, 26.315, 1.68893),
    (-273.215, 0.647, None),  # 10
    (93.763, 37.704, 1.51633),
    (-76.867, 25.043, None),
    (232.849, 15.832, 1.713),
    (-37.875, 3.236, 1.834),
    (100.301, 2.804, None),  # 15
    (-330.003, 7.593, 1.713),
    (-65.832, 156.7816, None),  # 17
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

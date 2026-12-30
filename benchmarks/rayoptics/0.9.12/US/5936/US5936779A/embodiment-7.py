"""Camera lens, 10 elements, 44.962 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-516.0167, 3.826, 1.7762),  # 1
    (-64.5429, 0.15, None),
    (24.4437, 4.5, 1.48915),
    (15.7543, 5.072, None),
    (-24.2995, 6.466, 1.69417),  # 5
    (33.8817, 2.236, None),
    (41.2966, 4.5, 1.85504),
    (-42.8563, 1.104, None),
    (0.0, 4.57, None),
    (-25.4911, 5.0, 1.48915),  # 10
    (-13.9304, 4.2, 1.64419),
    (-21.6077, 15.673, None),
    (-36.9119, 3.65, 1.80642),
    (50.6337, 8.314, 1.48915),
    (-35.2407, 8.788, None),  # 15
    (140.4621, 8.0, 1.49845),
    (-46.4675, 1.5, None),
    (71.7081, 4.5, 1.48915),
    (-5047.8462, 1.8, None),
    (0.0, 2.0, 1.51825),  # 20
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),
    (0.0, 4.0, None),
    (0.0, 55.0, 1.58566),
    (0.0, 1.0, None),  # 25
    (0.0, 10.0, 1.51825),
    (0.0, 1.141522, None),  # 27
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

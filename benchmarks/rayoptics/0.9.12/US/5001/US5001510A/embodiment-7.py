"""Camera lens, 6 elements, 36.759 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (325.859, 3.3316, 1.72),  # 1
    (-153.8113, 0.15, None),
    (31.4745, 2.47, 1.62041),
    (15.2028, 20.9973, None),
    (35.6602, 10.7681, 1.8044),  # 5
    (-65.5498, 0.3279, None),
    (0.0, 2.4901, None),
    (-24.0271, 1.96, 1.78472),
    (43.5331, 2.05, None),
    (-32.0967, 2.94, 1.62041),  # 10
    (-17.7915, 0.6, None),
    (281.1523, 3.46, 1.61272),
    (-25.2132, 48.28154, None),  # 13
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

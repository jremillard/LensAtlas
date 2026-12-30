"""Camera lens for looking at the measured surface, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-6.517, 6.814, 1.8467),  # 1
    (-8.251, 0.2, None),
    (-22.577, 4.522, 1.7995),
    (-15.16, 0.2, None),
    (-334.497, 4.137, 1.834),  # 5
    (-38.094, 11.0, None),
    (0.0, 20.0, None),
    (-331.277, 3.704, 1.5163),
    (-14.244, 0.2, None),
    (14.978, 3.948, 1.5163),  # 10
    (-134.19, 0.2, None),
    (6.779, 8.1067, 1.5163),
    (3.394, 1.54, None),  # 13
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
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))

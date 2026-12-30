"""Copying lens, 8 elements, 195.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-63.49, 1.36, 1.60729),  # 1
    (207.09, 0.59, None),
    (37.03, 3.93, 1.8061),
    (280.15, 0.36, None),
    (-753.65, 2.29, 1.834),  # 5
    (39.45, 1.43, None),
    (281.36, 2.49, 1.7725),
    (-52.92, 2.77, None),
    (0.0, 2.77, None),
    (52.92, 2.49, 1.7725),  # 10
    (-281.36, 1.43, None),
    (-39.45, 2.29, 1.834),
    (753.65, 0.36, None),
    (-280.15, 3.93, 1.8061),
    (-37.03, 0.59, None),  # 15
    (-207.09, 1.36, 1.60729),
    (63.49, 380.0736, None),  # 17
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

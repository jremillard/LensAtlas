"""Camera lens, 9 elements, 100 mm, f/0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (186.739, 12.374, 1.788309),  # 1
    (730.801, 0.99, None),
    (112.084, 21.778, 1.788309),
    (0.0, 6.827, 1.698951),
    (103.252, 24.252, None),  # 5
    (-117.029, 6.48, 1.7484),
    (242.508, 18.808, 1.788309),
    (-177.686, 21.782, None),
    (72.84, 17.224, 1.69734),
    (377.704, 22.563, None),  # 10
    (79.802, 20.491, 1.69734),
    (-79.802, 5.4, 1.698951),
    (202.9, 11.047, None),
    (-66.238, 4.356, 1.805182),
    (0.0, 2.792, None),  # 15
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

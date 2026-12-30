"""Camera lens, 7 elements, 100 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (49.019, 4.09, 1.60183),  # 1
    (31.749, 18.18, None),
    (49.215, 18.57, 1.57441),
    (-36.055, 9.09, 1.58258),
    (55.072, 10.23, None),  # 5
    (77.657, 16.19, 1.84979),
    (-39.517, 8.92, 1.73751),
    (79.522, 1.76, None),
    (153.97, 8.75, 1.75192),
    (-76.215, 27.27, None),  # 10
    (-36.73, 4.09, 1.60231),
    (-80.674, 45.5, None),  # 12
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

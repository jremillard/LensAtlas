"""Wide-angle lens, 6 elements, 1.32 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.066  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (21.3271, 1.0, 1.729),  # 1
    (5.0598, 4.46, None),
    (-13.5272, 1.7, 1.729),
    (7.1221, 3.34, None),
    (-35.6168, 1.53, 1.847),  # 5
    (-10.6926, 13.46, None),
    (0.0, 1.18, None),
    (11.9205, 0.99, 1.517),
    (-49.7611, 0.22, None),
    (8.0018, 2.73, 1.62),  # 10
    (-3.3597, 0.01, None),
    (-3.3579, 1.23, 1.847),
    (-7.4829, 1.5, None),
    (0.0, 0.55, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 3.292, None),  # 17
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

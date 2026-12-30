"""Lens for inspection cameras, 35 mm f/2, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.872, 4.5, 1.59522),  # 1
    (-68.277, 0.3, None),
    (14.752, 2.38, 1.7859),
    (26.491, 0.68, None),
    (18.377, 1.2, 1.51823),  # 5
    (9.327, 3.51, None),
    (0.0, 3.17, None),
    (-14.743, 4.5, 1.71736),
    (19.133, 5.07, 1.713),
    (-19.192, 0.3, None),  # 10
    (31.669, 2.16, 1.83481),
    (-120.942, 2.0, None),
    (63.546, 1.2, 1.8),
    (10.839, 3.85, None),
    (-10.338, 3.51, 1.713),  # 15
    (-15.015, 0.3, None),
    (31.719, 3.89, 1.83481),
    (-29.302, 14.33, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.9968715, None),  # 20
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
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))

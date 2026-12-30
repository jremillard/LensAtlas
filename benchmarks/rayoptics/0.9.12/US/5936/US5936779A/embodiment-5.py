"""Camera lens, 12 elements, 45.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (50.9877, 5.173, 1.71615),  # 1
    (-205.7361, 0.15, None),
    (20.3772, 2.383, 1.48915),
    (14.0173, 6.356, None),
    (-33.6415, 2.0, 1.67158),  # 5
    (33.6153, 2.043, None),
    (-157.4995, 5.285, 1.48915),
    (22.5607, 3.5, 1.85504),
    (-1646.0575, 2.128, None),
    (0.0, 3.293, None),  # 10
    (-201.9275, 7.545, 1.48915),
    (-15.4999, 3.599, 1.63004),
    (-35.4231, 12.161, None),
    (-40.3079, 2.699, 1.80642),
    (72.6733, 6.959, 1.48915),  # 15
    (-29.2135, 9.567, None),
    (116.5068, 9.854, 1.48915),
    (-29.9762, 2.0, 1.54212),
    (-50.0229, 1.35, None),
    (74.0591, 4.0, 1.48915),  # 20
    (-658.6796, 1.8, None),
    (0.0, 2.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),
    (0.0, 4.0, None),  # 25
    (0.0, 55.0, 1.58566),
    (0.0, 1.0, None),
    (0.0, 10.0, 1.51825),
    (0.0, 1.130524, None),  # 29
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

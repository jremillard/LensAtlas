"""Camera lens, 9 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (692.817, 9.686, 1.51633),  # 1
    (-9937.903, 0.432, None),
    (109.381, 5.394, 1.834),
    (48.797, 13.61, None),
    (95.592, 4.315, 1.51823),  # 5
    (45.047, 16.851, None),
    (-1945.009, 4.315, 1.51633),
    (72.837, 8.095, None),
    (172.095, 17.261, 1.68893),
    (-231.701, 0.647, None),  # 10
    (86.612, 46.717, 1.51633),
    (-76.792, 20.014, None),
    (885.867, 15.559, 1.6968),
    (-38.309, 3.236, 1.834),
    (114.318, 2.035, None),  # 15
    (-3540.812, 6.551, 1.6968),
    (-68.71, 159.658818, None),  # 17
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

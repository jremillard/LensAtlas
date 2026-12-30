"""Wide angle lens, 5 elements, 1.66 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 8  # not given in the patent
EPD = 0.083  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (21.998, 1.2, 1.71615),  # 1
    (4.545, 1.9, None),
    (-126.23, 1.0, 1.71615),
    (3.446, 5.5, None),
    (8.311, 2.8, 1.66151),  # 5
    (-18.545, 2.3, None),
    (7.249, 2.7, 1.71615),
    (-4.549, 0.1, None),
    (-3.446, 0.8, 1.85504),
    (-5.11, 0.0, None),  # 10
    (0.0, 4.5, 1.51825),
    (0.0, 1.883067, None),  # 12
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
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Camera lens, 6 elements, 6.1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-21.625, 1.0, 1.57),  # 1
    (5.07, 2.0, None),
    (26.677, 1.57, 1.9),
    (-10.897, 0.1, None),
    (5.589, 2.0, 1.85),  # 5
    (5.926, 1.15, None),
    (-15.432, 0.5, 1.92),
    (5.667, 2.83, 1.59),
    (-5.242, 0.1, None),
    (9.695, 3.38, 1.85),  # 10
    (77.028, 0.7, None),
    (0.0, 0.55, 1.517),
    (0.0, 3.62, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.125, None),  # 15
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

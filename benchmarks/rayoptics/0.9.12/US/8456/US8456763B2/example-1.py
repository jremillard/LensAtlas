"""Wide-angle lens, 6 elements, 2.66 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.13  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.2353, 0.8, 1.772),  # 1
    (3.639, 2.52, None),
    (8.0361, 0.75, 1.806),
    (3.6384, 0.934, None),
    (10.3857, 3.27, 1.847),  # 5
    (-47.8465, 2.59, None),
    (-22.6634, 1.61, 1.62),
    (-5.2156, 0.1, None),
    (0.0, 0.1, None),
    (7.4832, 3.16, 1.697),  # 10
    (-3.4625, 0.01, None),
    (-3.4604, 0.81, 1.847),
    (-14.0602, 2.0, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 2.38, None),  # 17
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

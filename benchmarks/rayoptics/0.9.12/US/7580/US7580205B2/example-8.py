"""Camera lens, 6 elements, 1.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.092  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.52, 2.17, 1.8348),  # 1
    (3.49, 2.18, None),
    (-169.95, 0.8, 1.7725),
    (2.82, 0.87, None),
    (19.13, 2.9, 1.8467),  # 5
    (-9.65, 1.56, None),
    (0.0, 0.33, None),
    (15.54, 2.97, 1.5831),
    (-4.86, 0.15, None),
    (6.13, 2.81, 1.5168),  # 10
    (-2.92, 0.91, 1.9229),
    (-6.07, 3.31, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.25, None),  # 14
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

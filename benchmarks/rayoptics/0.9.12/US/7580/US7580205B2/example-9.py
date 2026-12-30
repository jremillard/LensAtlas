"""Camera lens, 6 elements, 2.1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.84, 1.66, 1.8348),  # 1
    (4.77, 1.41, None),
    (0.0, 0.8, 1.7725),
    (2.78, 0.92, None),
    (14.58, 2.66, 1.834),  # 5
    (-8.71, 1.57, None),
    (0.0, 0.34, None),
    (53.83, 3.0, 1.883),
    (-5.83, 0.24, None),
    (8.92, 2.81, 1.755),  # 10
    (-2.88, 2.52, 1.9229),
    (-17.72, 2.23, None),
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

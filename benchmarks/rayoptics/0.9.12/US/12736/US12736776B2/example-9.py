"""Wide-angle lens, 8 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.921, 0.689, 1.497),  # 1
    (5.995, 0.1, None),
    (8.011, 0.22, 1.755),
    (4.327, 0.116, None),
    (6.405, 0.324, 1.564),  # 5
    (66.198, 0.34, None),
    (-63.481, 0.22, 1.65),
    (-63.5, 0.34, None),
    (7.264, 0.22, 1.567),
    (4.216, 0.24, None),  # 10
    (6.104, 0.439, 1.544),
    (-3.922, 0.15, None),
    (-5.924, 0.285, 1.635),
    (-6.943, 0.9, None),
    (63.531, 0.226, 1.535),  # 15
    (1.7, 0.25, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.332, None),  # 18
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

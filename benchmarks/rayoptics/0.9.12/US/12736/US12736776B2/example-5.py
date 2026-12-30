"""Wide-angle lens, 8 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.017, 0.625, 1.497),  # 1
    (6.068, 0.1, None),
    (7.997, 0.22, 1.68),
    (4.838, 0.1, None),
    (5.776, 0.316, 1.535),  # 5
    (33.039, 0.376, None),
    (-166.972, 0.222, 1.65),
    (-186.188, 0.206, None),
    (-7.1, 0.257, 1.535),
    (-7.169, 0.161, None),  # 10
    (3.534, 0.29, 1.614),
    (2.568, 0.188, None),
    (6.442, 0.43, 1.544),
    (-3.499, 0.741, None),
    (21.814, 0.36, 1.535),  # 15
    (1.568, 0.2, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.597, None),  # 18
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

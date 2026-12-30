"""Camera lens, 7 elements, 35.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.6, 3.28, 1.7725),  # 1
    (127.73, 0.97, None),
    (-60.21, 1.35, 1.62588),
    (20.49, 1.79, None),
    (-39.22, 1.39, 1.57099),  # 5
    (57.97, 2.71, 1.7725),
    (-26.93, 1.77, None),
    (0.0, 2.19, None),
    (19.78, 2.6, 1.834),
    (-103.02, 0.83, None),  # 10
    (-26.64, 1.47, 1.71736),
    (21.09, 1.67, None),
    (-30.68, 3.01, 1.6935),
    (-14.88, 25.692203, None),  # 14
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

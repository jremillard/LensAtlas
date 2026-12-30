"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (503.02, 12.0, 1.7106),  # 1
    (8000.0, 0.49, None),
    (129.68, 4.5, 1.5168),
    (47.32, 24.0, None),
    (107.68, 4.5, 1.5168),  # 5
    (48.74, 20.34, None),
    (102.15, 26.43, 1.7755),
    (595.24, 14.5, None),
    (661.38, 7.97, 1.7425),
    (-157.21, 8.6, None),  # 10
    (-146.67, 10.65, 1.8052),
    (180.86, 5.0, None),
    (-393.08, 9.5, 1.6214),
    (-66.72, 0.49, None),
    (-726.22, 7.9, 1.6583),  # 15
    (-116.36, 149.613005, None),  # 16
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

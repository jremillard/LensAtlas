"""Camera lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (741.89, 7.29, 1.6975),  # 1
    (-9737.1, 0.4, None),
    (106.02, 5.67, 1.5168),
    (47.11, 17.31, None),
    (176.84, 5.05, 1.5168),  # 5
    (54.71, 32.45, None),
    (173.3, 20.82, 1.834),
    (7558.58, 18.07, None),
    (130.26, 10.88, 1.67),
    (-427.84, 15.47, None),  # 10
    (-665.16, 7.86, 1.8052),
    (109.14, 4.12, None),
    (-675.77, 8.12, 1.5168),
    (-70.39, 0.4, None),
    (-3960.4, 7.0, 1.6214),  # 15
    (-134.18, 152.212017, None),  # 16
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

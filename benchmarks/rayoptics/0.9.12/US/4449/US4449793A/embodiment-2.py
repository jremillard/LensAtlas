"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (231.44, 15.5, 1.5182),  # 1
    (849.42, 0.41, None),
    (114.14, 9.96, 1.618),
    (54.61, 24.31, None),
    (130.46, 8.65, 1.618),  # 5
    (58.01, 17.34, None),
    (1046.19, 48.04, 1.8052),
    (-298.52, 10.0, None),
    (160.59, 8.88, 1.8052),
    (316.29, 8.5, None),  # 10
    (912.95, 20.16, 1.7725),
    (-115.67, 1.02, None),
    (-174.24, 8.01, 1.8052),
    (143.54, 10.0, None),
    (-302.19, 4.5, 1.8052),  # 15
    (932.91, 13.0, 1.7425),
    (-114.53, 20.0, None),
    (-577.66, 14.0, 1.6968),
    (-140.89, 0.6, None),
    (1035.77, 10.0, 1.6968),  # 20
    (-536.42, 151.075113, None),  # 21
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

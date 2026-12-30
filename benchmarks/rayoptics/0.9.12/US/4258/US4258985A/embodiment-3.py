"""Camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2134.43, 13.5, 1.6935),  # 1
    (-2066.01, 0.52, None),
    (131.97, 6.0, 1.5168),
    (56.0, 12.0, None),
    (121.73, 6.0, 1.5168),  # 5
    (53.51, 30.72, None),
    (98.13, 31.77, 1.6975),
    (-110.52, 9.41, 1.5176),
    (-338.65, 14.5, None),
    (-315.46, 10.97, 1.6676),  # 10
    (-84.17, 8.6, None),
    (-65.53, 10.65, 1.8052),
    (228.02, 5.3, None),
    (-261.01, 11.0, 1.757),
    (-71.1, 0.52, None),  # 15
    (1231.72, 13.0, 1.705),
    (-139.66, 128.7753, None),  # 17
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

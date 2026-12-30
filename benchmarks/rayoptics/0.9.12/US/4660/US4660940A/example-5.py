"""Camera lens, 9 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (686.459, 9.352, 1.51633),  # 1
    (-7573.795, 0.431, None),
    (101.154, 5.394, 1.834),
    (48.453, 8.464, None),
    (70.767, 4.746, 1.63854),  # 5
    (38.676, 17.393, None),
    (-4507.249, 4.315, 1.56883),
    (63.549, 6.595, None),
    (120.137, 17.259, 1.68893),
    (-243.899, 0.647, None),  # 10
    (92.382, 43.504, 1.51633),
    (-65.531, 19.57, None),
    (747.212, 10.742, 1.713),
    (-36.074, 3.236, 1.834),
    (109.879, 2.242, None),  # 15
    (-790.431, 6.362, 1.713),
    (-67.993, 159.302907, None),  # 17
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

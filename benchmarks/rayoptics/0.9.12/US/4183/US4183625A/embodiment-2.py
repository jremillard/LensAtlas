"""Camera lens, 14 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (166.667, 19.12, 1.60327),  # 1
    (355.034, 0.49, None),
    (147.059, 4.9, 1.80454),
    (59.804, 17.16, None),
    (102.941, 3.92, 1.80454),  # 5
    (60.294, 19.61, None),
    (352.446, 4.41, 1.80186),
    (96.314, 19.61, 1.59507),
    (-606.387, 0.49, None),
    (121.569, 3.92, 1.77279),  # 10
    (63.725, 16.67, None),
    (137.76, 29.9, 1.77279),
    (-56.618, 3.92, 1.52),
    (281.863, 12.25, 1.74077),
    (-755.642, 25.98, None),  # 15
    (-196.275, 4.41, 1.79668),
    (230.392, 19.61, 1.51714),
    (-101.407, 0.49, None),
    (-235.294, 3.92, 1.80537),
    (105.779, 22.06, 1.50153),  # 20
    (-89.706, 0.49, None),
    (1960.784, 15.69, 1.58913),
    (-169.466, 190.3494, None),  # 23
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

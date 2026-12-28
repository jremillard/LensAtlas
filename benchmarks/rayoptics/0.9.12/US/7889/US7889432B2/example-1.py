"""US7889432B2/example-1: microscope objective, 17 elements, 5 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius (0 is flat), thickness, index
    (10.5764, 3.7, 1.65412),  # 1
    (-62.41, 4.2, 1.603),
    (6.7892, 3.7, None),
    (-5.8298, 3.7, 1.72916),
    (-136.4169, 4.8, 1.49782),  # 5
    (-8.2812, 0.2, None),
    (-33.6538, 1.0, 1.6516),
    (30.013, 4.9, 1.43385),
    (-12.1848, 1.2, 1.72916),
    (-18.597, 0.6, None),  # 10
    (22.1706, 5.3, 1.43425),
    (-13.6514, 1.0, 1.816),
    (60.1991, 3.0, 1.49782),
    (-33.0211, 0.15, None),
    (20.8331, 7.8, 1.43425),  # 15
    (-13.7427, 1.0, 1.72916),
    (-31.7086, 0.15, None),
    (15.2912, 7.7, 1.49782),
    (-13.4779, 1.0, 1.51742),
    (-130.1706, 0.15, None),  # 20
    (7.9243, 3.1, 1.49782),
    (13.2217, 0.1, None),
    (4.5075, 4.1, 1.816),
    (1.8603, 0.8, 1.4585),
    (0.0, 0.8, 1.33255),  # 25
    (0.0, 0.17, 1.52439),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))

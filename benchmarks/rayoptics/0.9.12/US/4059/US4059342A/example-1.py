"""US4059342A/example-1: microscope objective, 7 elements, 1 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius (0 is flat), thickness, index
    (-8.8456, 0.7584, 1.48656),  # 1
    (-1.2289, 0.1724, 1.64),
    (-6.1689, 0.0689, None),
    (4.445, 0.5171, 1.618),
    (-73.2347, 0.1724, None),  # 5
    (1.3354, 1.0686, 1.43389),
    (-1.7615, 0.1724, 1.74),
    (49.3888, 0.1551, None),
    (1.1717, 0.4137, 1.43389),
    (8.7677, 0.0172, None),  # 10
    (0.5966, 0.586, 1.7725),
    (0.7729, 0.11417, None),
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
print(json.dumps(out))

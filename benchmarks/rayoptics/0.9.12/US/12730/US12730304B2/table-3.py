"""US12730304B2/table-3: microscope objective, 15 elements, 8.225 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.45

ROWS = [  # radius (0 is flat), thickness, index
    (-44.873, 1.0, 1.581),  # 1
    (14.04, 25.0, 1.613),
    (22.604, 6.243, None),
    (-42.712, 6.106, 1.589),
    (-18.702, 1.669, 1.673),  # 5
    (-42.806, 0.631, None),
    (88.252, 8.081, 1.847),
    (-142.575, 10.312, None),
    (77.638, 25.0, 1.637),
    (45.052, 17.776, 1.439),  # 10
    (-26.083, 10.845, 1.713),
    (-37.642, 4.54, None),
    (60.618, 8.938, 1.439),
    (-46.368, 2.138, 1.637),
    (24.348, 9.896, 1.592),  # 15
    (-205.611, 0.544, None),
    (25.823, 13.153, 1.487),
    (73.714, 0.664, None),
    (13.538, 7.99, 1.456),
    (25.889, 0.1, None),  # 20
    (8.331, 6.725, 1.883),
    (2.084, 1.957, 1.459),
    (0.0, 0.302, 1.333),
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

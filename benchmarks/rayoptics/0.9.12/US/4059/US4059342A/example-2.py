"""US4059342A/example-2: microscope objective, 10 elements, 1 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.7

ROWS = [  # radius (0 is flat), thickness, index
    (5.7173, 0.2375, 1.48749),  # 1
    (1.8929, 0.7126, 1.43389),
    (-1.5637, 0.2375, 1.62041),
    (82.7506, 0.0499, None),
    (3.9309, 0.3563, 1.43389),  # 5
    (21.0727, 3.0879, None),
    (-9.1119, 0.5226, 1.43389),
    (-1.2, 0.1924, 1.6134),
    (-2.8432, 0.0238, None),
    (1.877, 0.3563, 1.43389),  # 10
    (-8.076, 0.0938, None),
    (0.9157, 0.4941, 1.43389),
    (-12.6485, 0.0974, 1.6134),
    (3.4209, 0.0143, None),
    (0.5202, 0.6627, 1.48656),  # 15
    (0.2981, 0.0509, None),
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

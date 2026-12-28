"""US4037934A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.9

ROWS = [  # radius (0 is flat), thickness, index
    (-7.543, 0.764, 1.487),  # 1
    (-1.212, 0.174, 1.618),
    (-5.787, 0.069, None),
    (8.101, 0.933, 1.618),
    (-16.383, 0.78, None),  # 5
    (1.396, 1.077, 1.4339),
    (-1.755, 0.139, 1.74),
    (-21.33, 0.156, None),
    (1.164, 0.417, 1.4339),
    (5.722, 0.017, None),  # 10
    (0.591, 0.59, 1.774),
    (0.704, 0.107, None),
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

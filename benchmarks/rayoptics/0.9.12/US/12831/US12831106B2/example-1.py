"""US12831106B2/example-1: microscope objective, 7 elements, 100 mm, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius (0 is flat), thickness, index
    (17.298, 5.026, 1.456),  # 1
    (-187.183, 0.298, None),
    (20.552, 3.73, 1.43425),
    (-55.78, 1.0, 1.834),
    (796.845, 3.971, None),  # 5
    (-76.703, 1.646, 1.66382),
    (-22.327, 1.0, 1.788),
    (26.025, 19.399, None),
    (-8.657, 1.0, 1.6516),
    (-23.922, 15.409, None),  # 10
    (53.74, 2.661, 1.673),
    (-31.936, 9.09, None),
    (0.0, 0.17, 1.52216),
    (0.0, -0.08724, None),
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

"""US4027951A/example-ii: microscope objective, 7 elements, 74.718 mm, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.9549

ROWS = [  # radius (0 is flat), thickness, index
    (26.584, 3.3, 1.50032),  # 1
    (-21.0, 1.4, 1.71736),
    (-70.1, 0.3, None),
    (16.559, 3.5, 1.58894),
    (53.1, 14.5, None),  # 5
    (20.8, 2.0, 1.7495),
    (7.956, 4.0, None),
    (-4.62, 0.8, 1.51823),
    (21.2, 2.5, 1.76182),
    (-18.1, 10.0, None),  # 10
    (95.5, 2.5, 1.65128),
    (-17.0, 4.0, None),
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

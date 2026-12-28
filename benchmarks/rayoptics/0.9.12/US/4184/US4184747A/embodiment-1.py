"""US4184747A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.1815, 0.1801, 1.61484),  # 1
    (5.3865, 0.8023, 1.72),
    (-1.8502, 3.385, None),
    (2.5774, 0.8296, 1.4925),
    (-1.9211, 0.2182, 1.80741),  # 5
    (35.0845, 0.0537, None),
    (2.0299, 0.9118, 1.4925),
    (-1.9721, 0.2101, 1.57501),
    (-70.2367, 0.0345, None),
    (1.2888, 0.3976, 1.4925),  # 10
    (8.697, 0.0252, None),
    (0.8883, 0.8512, 1.8044),
    (0.482, 0.1374, None),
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

"""US4027951A/example-iii: microscope objective, 9 elements, 108.68 mm, NA 0.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.52062

ROWS = [  # radius (0 is flat), thickness, index
    (24.419, 2.2, 1.50032),  # 1
    (-25.3, 0.8, 1.67163),
    (-51.0, 0.2, None),
    (17.335, 2.1, 1.58894),
    (-27.84, 0.8, 1.7495),  # 5
    (110.0, 15.2, None),
    (27.0, 1.0, 1.74443),
    (5.03, 7.8, None),
    (-5.72, 0.8, 1.74443),
    (8.0, 2.4, 1.76182),  # 10
    (-27.0, 8.8, None),
    (-24.0, 1.7, 1.62004),
    (-17.0, 0.2, None),
    (-74.0, 2.9, 1.713),
    (-16.3, 2.0, None),  # 15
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

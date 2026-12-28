"""US6822805B2/data-6: microscope objective, 18 elements, 1.8 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.24

ROWS = [  # radius (0 is flat), thickness, index
    (2.956, 3.35, 1.508551),  # 1
    (2.56, 0.71, None),
    (-2.266, 3.13, 1.468033),
    (7.9, 14.18, None),
    (96.867, 3.56, 1.468033),  # 5
    (-7.356, 0.93, None),
    (-5.278, 1.26, 1.508551),
    (11.645, 0.48, None),
    (14.597, 3.75, 1.468033),
    (-13.845, 0.11, None),  # 10
    (13.179, 5.16, 1.468033),
    (-11.92, 0.95, None),
    (-9.147, 1.22, 1.508551),
    (17.384, 0.33, None),
    (18.543, 6.09, 1.468033),  # 15
    (-11.843, 0.1, None),
    (-20.276, 1.0, 1.508551),
    (14.645, 0.3, None),
    (15.06, 5.71, 1.468033),
    (-14.276, 0.1, None),  # 20
    (-296.265, 1.0, 1.508551),
    (9.078, 0.22, None),
    (9.221, 5.72, 1.468033),
    (-13.321, 0.3, None),
    (-12.604, 0.96, 1.508551),  # 25
    (-75.401, 0.11, None),
    (12.569, 1.21, 1.508551),
    (5.957, 0.84, None),
    (7.437, 3.15, 1.468033),
    (-67.082, 0.11, None),  # 30
    (8.44, 2.19, 1.468033),
    (18.153, 0.12, None),
    (4.761, 2.28, 1.468033),
    (7.583, 0.1, None),
    (2.617, 2.21, 1.508551),  # 35
    (8.399, 0.49, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
print(json.dumps(out))

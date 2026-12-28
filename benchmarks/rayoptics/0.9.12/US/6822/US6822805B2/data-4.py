"""US6822805B2/data-4: microscope objective, 18 elements, 1.8 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.2196

ROWS = [  # radius (0 is flat), thickness, index
    (3.22, 4.2, 1.508551),  # 1
    (2.26, 0.7, None),
    (-2.05, 4.2, 1.468033),
    (7.14, 6.04, None),
    (-48.6, 2.41, 1.468033),  # 5
    (-4.35, 0.74, None),
    (-3.44, 1.0, 1.508551),
    (17.97, 0.2, None),
    (19.16, 2.75, 1.468033),
    (-9.07, 0.1, None),  # 10
    (9.24, 6.39, 1.468033),
    (-8.33, 0.47, None),
    (-7.06, 2.16, 1.508551),
    (10.48, 0.21, None),
    (10.85, 5.13, 1.468033),  # 15
    (-8.18, 0.22, None),
    (-7.95, 1.07, 1.508551),
    (16.07, 0.05, None),
    (13.98, 4.68, 1.468033),
    (-10.32, 0.1, None),  # 20
    (44.97, 1.0, 1.508551),
    (6.94, 0.22, None),
    (7.07, 4.49, 1.468033),
    (-11.02, 0.21, None),
    (-10.43, 0.96, 1.508551),  # 25
    (-90.51, 0.1, None),
    (11.3, 0.9, 1.508551),
    (4.54, 0.58, None),
    (5.46, 2.61, 1.468033),
    (-210.58, 0.1, None),  # 30
    (6.43, 1.82, 1.468033),
    (16.52, 0.1, None),
    (3.96, 1.87, 1.468033),
    (7.91, 0.1, None),
    (1.95, 1.87, 1.508551),  # 35
    (5.67, 0.26, None),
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

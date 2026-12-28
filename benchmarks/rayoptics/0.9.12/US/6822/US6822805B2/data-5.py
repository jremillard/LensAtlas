"""US6822805B2/data-5: microscope objective, 18 elements, 1.8 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.4175

ROWS = [  # radius (0 is flat), thickness, index
    (2.999, 3.49, 1.508551),  # 1
    (2.601, 0.7, None),
    (-2.257, 2.21, 1.468033),
    (7.833, 14.27, None),
    (89.945, 3.81, 1.468033),  # 5
    (-7.157, 0.9, None),
    (-5.196, 2.06, 1.508551),
    (11.625, 0.46, None),
    (14.552, 3.53, 1.468033),
    (-13.95, 0.1, None),  # 10
    (13.156, 5.02, 1.468033),
    (-11.858, 0.92, None),
    (-9.065, 1.23, 1.508551),
    (17.345, 0.3, None),
    (18.583, 6.37, 1.468033),  # 15
    (-11.733, 0.1, None),
    (-19.866, 1.62, 1.508551),
    (15.029, 0.3, None),
    (15.409, 6.34, 1.468033),
    (-14.071, 0.1, None),  # 20
    (-285.035, 1.0, 1.508551),
    (9.294, 0.22, None),
    (9.444, 5.8, 1.468033),
    (-14.005, 0.3, None),
    (-13.218, 0.98, 1.508551),  # 25
    (-95.141, 0.1, None),
    (12.218, 1.21, 1.508551),
    (5.923, 0.85, None),
    (7.454, 3.24, 1.468033),
    (-32.832, 0.1, None),  # 30
    (9.475, 2.14, 1.468033),
    (20.47, 0.1, None),
    (4.085, 2.26, 1.468033),
    (6.056, 0.1, None),
    (2.38, 2.21, 1.508551),  # 35
    (6.474, 0.27, None),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))

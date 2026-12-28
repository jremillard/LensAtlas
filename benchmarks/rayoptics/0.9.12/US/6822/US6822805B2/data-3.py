"""US6822805B2/data-3: microscope objective, 18 elements, 1.8 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.2371

ROWS = [  # radius (0 is flat), thickness, index
    (2.496, 2.69, 1.508551),  # 1
    (2.418, 0.82, None),
    (-2.299, 0.66, 1.508551),
    (2.936, 5.51, None),
    (2722.214, 2.17, 1.468033),  # 5
    (-3.96, 0.57, None),
    (-3.118, 1.01, 1.508551),
    (14.995, 0.2, None),
    (16.088, 2.75, 1.468033),
    (-7.926, 0.1, None),  # 10
    (8.475, 3.98, 1.468033),
    (-8.753, 0.47, None),
    (-7.219, 1.0, 1.508551),
    (8.794, 0.2, None),
    (9.061, 4.57, 1.468033),  # 15
    (-7.793, 0.1, None),
    (-7.886, 1.0, 1.508551),
    (12.013, 0.1, None),
    (11.073, 4.14, 1.468033),
    (-11.196, 0.1, None),  # 20
    (45.342, 1.0, 1.508551),
    (6.501, 0.2, None),
    (6.592, 4.39, 1.468033),
    (-9.218, 0.2, None),
    (-8.802, 0.96, 1.508551),  # 25
    (67.692, 0.1, None),
    (8.797, 0.9, 1.508551),
    (4.506, 0.52, None),
    (5.351, 2.58, 1.468033),
    (-69.28, 0.1, None),  # 30
    (6.678, 1.74, 1.468033),
    (17.761, 0.1, None),
    (4.11, 1.83, 1.468033),
    (9.169, 0.1, None),
    (1.817, 1.87, 1.508551),  # 35
    (4.546, 0.27, None),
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

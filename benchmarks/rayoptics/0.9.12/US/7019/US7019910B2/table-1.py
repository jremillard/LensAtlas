"""US7019910B2/table-1: microscope objective, 21 elements, 1.3333 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.3964

ROWS = [  # radius (0 is flat), thickness, index
    (18.313, 1.5, 1.508551),  # 1
    (-4.0356, 0.05, None),
    (-10.6695, 1.0, 1.468033),
    (1.7127, 5.5, None),
    (-30.3842, 1.0, 1.508551),  # 5
    (9.8514, 0.05, None),
    (7.192, 2.8, 1.468033),
    (-4.0071, 0.3, None),
    (-3.5732, 1.0, 1.508551),
    (27.4055, 1.8, None),  # 10
    (-41.7404, 3.5, 1.468033),
    (-7.0048, 0.1, None),
    (-34.672, 1.5, 1.508551),
    (9.9195, 0.02, None),
    (9.9195, 2.7, 1.468033),  # 15
    (-30.6023, 0.3, None),
    (-2610.3417, 1.5, 1.508551),
    (12.6456, 0.1, None),
    (12.6456, 3.4, 1.468033),
    (-11.6587, 0.1, None),  # 20
    (-23.9793, 1.5, 1.508551),
    (9.2663, 0.02, None),
    (9.2663, 2.9, 1.468033),
    (-23.172, 0.1, None),
    (58.9093, 2.4, 1.468033),  # 25
    (-9.8492, 0.02, None),
    (-9.8492, 1.5, 1.508551),
    (71.0504, 0.2, None),
    (15.0571, 2.6, 1.468033),
    (-10.4603, 0.02, None),  # 30
    (-10.4603, 1.4, 1.508551),
    (63.2383, 0.5, None),
    (6.3932, 2.5, 1.468033),
    (-15.2835, 0.02, None),
    (-15.2835, 1.1, 1.508551),  # 35
    (13.0257, 0.1, None),
    (3.3054, 2.1, 1.468033),
    (-116.3432, 0.02, None),
    (-116.3432, 0.7, 1.508551),
    (5.1142, 0.2, None),  # 40
    (1.007, 1.02, 1.508551),
    (1.007, 0.418, None),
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

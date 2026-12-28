"""US7050223B1/table-1: microscope objective, 16 elements, 1.6 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 2.88

ROWS = [  # radius (0 is flat), thickness, index
    (-11.7442, 1.0, 1.468033),  # 1
    (3.9748, 1.8, 1.508551),
    (-35.5703, 10.5044, None),
    (-17.1649, 1.8, 1.468033),
    (-4.9685, 1.0, 1.508551),  # 5
    (4.5852, 2.4491, None),
    (15.3526, 1.5, 1.508551),
    (7.9818, 3.6991, 1.468033),
    (-8.0439, 0.5, None),
    (-46.0867, 1.5, 1.508551),  # 10
    (5.5509, 4.7, 1.468033),
    (-6.9453, 1.5, 1.508551),
    (-55.5878, 0.3, None),
    (9.8177, 3.3, 1.468033),
    (-6.5944, 1.5, 1.508551),  # 15
    (5.2007, 3.0, 1.468033),
    (-23.3873, 0.3, None),
    (5.4651, 4.0, 1.468033),
    (-6.6947, 1.2, 1.508551),
    (8.4514, 0.15, None),  # 20
    (2.6823, 1.779, 1.468033),
    (14.1404, 0.1, None),
    (0.9149, 0.8568, 1.508551),
    (0.7759, 0.4424, None),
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

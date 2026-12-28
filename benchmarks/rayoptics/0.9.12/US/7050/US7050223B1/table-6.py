"""US7050223B1/table-6: microscope objective, 18 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius (0 is flat), thickness, index
    (76.4922, 1.7, 1.499683),  # 1
    (-3.203, 1.0, 1.462093),
    (4.7127, 7.2445, None),
    (-16.8497, 1.0, 1.499683),
    (5.4666, 2.3, 1.462093),  # 5
    (-3.735, 1.0, 1.499683),
    (6.2505, 1.942, None),
    (731.5254, 2.0, 1.499683),
    (14.4505, 3.0, 1.462093),
    (-12.8003, 0.2, None),  # 10
    (29.5998, 2.5, 1.462093),
    (-11.0979, 0.1, None),
    (-67.3707, 1.5, 1.499683),
    (8.0263, 4.5, 1.462093),
    (-9.6623, 1.5, 1.499683),  # 15
    (-40.8014, 0.2, None),
    (13.4739, 3.9, 1.462093),
    (-10.148, 1.5, 1.499683),
    (6.1526, 4.0, 1.462093),
    (-19.087, 0.4, None),  # 20
    (5.5523, 4.0, 1.462093),
    (-7.3997, 1.2, 1.499683),
    (2.4823, 1.5523, 1.462093),
    (-49.3954, 0.1, None),
    (1.0087, 1.0852, 1.499683),  # 25
    (1.1202, 0.4004, None),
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

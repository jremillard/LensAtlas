"""US7050223B1/table-8: microscope objective, 18 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 2.3999

ROWS = [  # radius (0 is flat), thickness, index
    (45.2603, 1.7, 1.499683),  # 1
    (-3.1827, 1.0, 1.462093),
    (4.7881, 7.2255, None),
    (-18.3383, 1.0, 1.499683),
    (5.504, 2.3, 1.414963),  # 5
    (-3.89, 1.0, 1.499683),
    (6.3024, 2.111, None),
    (380.5331, 1.9205, 1.499683),
    (13.8729, 3.0, 1.462093),
    (-12.4744, 0.2, None),  # 10
    (29.0722, 2.5, 1.462093),
    (-11.1475, 0.1, None),
    (-79.4258, 1.5, 1.499683),
    (8.2853, 4.5, 1.462093),
    (-9.5611, 1.5, 1.499683),  # 15
    (-37.7683, 0.2, None),
    (13.513, 3.9, 1.462093),
    (-10.1688, 1.5, 1.499683),
    (6.2094, 4.0, 1.462093),
    (-20.5139, 0.4, None),  # 20
    (5.6057, 4.0, 1.462093),
    (-7.5483, 1.2, 1.499683),
    (2.4795, 1.6852, 1.462093),
    (-153.0501, 0.1, None),
    (1.0066, 1.0912, 1.499683),  # 25
    (1.1597, 0.3853, None),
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

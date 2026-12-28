"""US7019910B2/table-6: microscope objective, 18 elements, 3.1746 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 5.7454

ROWS = [  # radius (0 is flat), thickness, index
    (33.0, 2.5, 1.508551),  # 1
    (-9.6434, 0.1736, None),
    (-8.6117, 1.3, 1.468033),
    (13.4675, 1.4, None),
    (-16.3383, 2.8, 1.468033),  # 5
    (-8.1444, 0.1, None),
    (-15.554, 1.4, 1.508551),
    (7.5117, 3.848, None),
    (-356.43, 1.9, 1.508551),
    (15.4376, 0.8, None),  # 10
    (37.7818, 3.3, 1.468033),
    (-21.6588, 0.4, None),
    (38.5138, 5.3, 1.468033),
    (-9.3059, 0.1088, None),
    (-9.2065, 1.8, 1.508551),  # 15
    (17.9557, 0.4808, None),
    (21.6045, 5.8, 1.468033),
    (-14.5691, 0.3, None),
    (22.5022, 5.75, 1.468033),
    (-15.3763, 0.05, None),  # 20
    (-15.3763, 1.8, 1.508551),
    (16.2615, 0.05, None),
    (13.6015, 6.5, 1.468033),
    (-16.4439, 0.05, None),
    (-16.4439, 1.8, 1.508551),  # 25
    (11.0103, 0.2968, None),
    (11.6783, 5.7, 1.468033),
    (-16.8037, 0.3, None),
    (8.1452, 4.4, 1.468033),
    (-43.3114, 0.3268, None),  # 30
    (-25.185, 1.2, 1.508551),
    (8.3322, 0.2, None),
    (3.243, 2.5, 1.468033),
    (4.6685, 0.1, None),
    (2.1486, 1.72, 1.508551),  # 35
    (2.1244, 0.417, None),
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

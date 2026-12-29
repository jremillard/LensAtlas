"""US6842298B1/table-1: catadioptric microscope objective, 12 elements, 9.3753 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 1
EPD = 15.001

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.188841, None),  # 1: stop
    (-81.627908, 3.5, 1.560287),
    (-18.040685, 22.449116, None),
    (18.74457, 2.0, 1.560287),
    (795.137592, 1.998104, None),  # 5
    (84.996662, 5.0, 1.560287),
    (40.302422, 97.532362, None),
    (-78.567476, 5.0, 1.560287),
    (-132.110046, -5.0, "mirror"),
    (-78.567476, -97.532362, None),  # 10
    (40.302422, -5.0, 1.560287),
    (84.996662, 5.0, "mirror"),
    (40.302422, 97.532362, None),
    (-78.567476, 5.0, 1.560287),
    (-132.110046, 14.180612, None),  # 15
    (41.906043, 2.999944, 1.560287),
    (-19.645329, 0.499948, None),
    (10.206534, 6.643053, 1.560287),
    (6.314274, 5.385248, None),
    (-6.571777, 8.442713, 1.560287),  # 20
    (-11.608676, 19.085531, None),
    (29.380754, 2.999908, 1.560287),
    (25.288697, 4.186877, None),
    (55.554188, 6.84081, 1.560287),
    (-51.735654, 0.5, None),  # 25
    (53.425082, 5.141563, 1.560287),
    (-275.827116, 0.5, None),
    (27.209707, 5.295973, 1.560287),
    (85.400041, 0.5, None),
    (13.757522, 6.782701, 1.560287),  # 30
    (69.464423, 8.236734, None),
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
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))

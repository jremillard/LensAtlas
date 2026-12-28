"""US7646533B2/table-1: catadioptric microscope objective, 12 elements, 4.0002 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 7.7604

ROWS = [  # radius (0 is flat), thickness, index
    (25.245, 1.25, 1.499683),  # 1
    (7.348, 2.0, None),
    (40.258, 2.0, 1.499683),
    (-42.215, 0.1, None),
    (19.413, 2.25, 1.499683),  # 5
    (-655.879, 0.1, None),
    (6.345, 1.499, 1.499683),
    (5.264, 4.413, None),
    (-8.33, 2.241, 1.499683),
    (-7.445, 2.0, None),  # 10
    (107.69, 6.435, 1.499683),
    (-14.353, 0.5, None),
    (-19.543, 2.0, 1.499683),
    (-11.311, 0.1, None),
    (-21.046, 2.0, 1.499683),  # 15
    (-10.797, 0.1, None),
    (7.342, 2.5, 1.499683),
    (-154.636, 1.999, None),
    (0.0, 9.271, None),
    (-132.032, 2.25, 1.499683),  # 20
    (-135.713, 1.053, None),
    (91.236, 3.466, 1.499683),
    (0.0, -3.466, "mirror"),
    (91.236, -1.053, None),
    (-135.713, -2.25, 1.499683),  # 25
    (-132.032, -9.271, None),
    (19.013, 9.271, "mirror"),
    (-132.032, 2.25, 1.499683),
    (-135.713, 1.053, None),
    (91.236, 3.466, 1.499683),  # 30
    (0.0, 0.3, None),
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

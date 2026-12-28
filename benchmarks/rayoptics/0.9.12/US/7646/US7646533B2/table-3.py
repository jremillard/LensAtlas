"""US7646533B2/table-3: catadioptric microscope objective, 12 elements, 3.9999 mm, NA 0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 7.7599

ROWS = [  # radius (0 is flat), thickness, index
    (35.572, 2.5, 1.499683),  # 1
    (-42.996, 0.1, None),
    (22.702, 1.25, 1.499683),
    (6.601, 2.5, None),
    (22.179, 1.25, 1.499683),  # 5
    (9.777, 4.529, None),
    (12.902, 3.0, 1.499683),
    (-166.609, 0.1, None),
    (9.209, 2.75, 1.499683),
    (19.323, 0.1, None),  # 10
    (6.418, 3.0, 1.499683),
    (9.66, 1.095, None),
    (9.92, 1.249, 1.499683),
    (3.831, 4.074, None),
    (9.999, 3.464, 1.499683),  # 15
    (-5.505, 0.1, None),
    (6.407, 2.0, 1.499683),
    (130.998, 2.0, None),
    (0.0, 1.903, None),
    (0.0, 6.651, None),  # 20
    (1145.4, 1.5, 1.499683),
    (41.017, 1.657, None),
    (28.492, 3.353, 1.499683),
    (0.0, -3.353, "mirror"),
    (28.492, -1.657, None),  # 25
    (41.017, -1.5, 1.499683),
    (1145.4, -6.651, None),
    (16.492, 6.651, "mirror"),
    (1145.4, 1.5, 1.499683),
    (41.017, 1.657, None),  # 30
    (28.492, 3.353, 1.499683),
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

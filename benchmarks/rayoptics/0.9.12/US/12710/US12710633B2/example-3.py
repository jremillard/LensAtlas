"""US12710633B2/example-3: microscope objective, 15 elements, 16.67 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 33.34

ROWS = [  # radius (0 is flat), thickness, index
    (24.699, 8.2, 1.883),  # 1
    (-434.518, 1.29, 1.734),
    (17.007, 12.0, None),
    (-21.128, 1.2, 1.7292),
    (66.192, 6.8, 1.4978),  # 5
    (-34.455, 0.15, None),
    (69.507, 1.2, 1.816),
    (34.217, 10.0, 1.4343),
    (-44.923, 0.3, None),
    (34.377, 9.0, 1.4978),  # 10
    (-132.395, 0.15, None),
    (50.11, 8.0, 1.4339),
    (-63.797, 1.8, 1.7432),
    (20.736, 9.2, 1.4978),
    (-125.876, 0.15, None),  # 15
    (26.675, 7.8, 1.4339),
    (-49.191, 1.5, 1.6935),
    (-100.0, 0.15, None),
    (13.857, 5.2, 1.5924),
    (37.602, 0.15, None),  # 20
    (11.493, 6.5, 1.883),
    (3.501, 2.0, 1.4585),
    (0.0, 2.3, 1.33),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))

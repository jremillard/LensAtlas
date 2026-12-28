"""US12710633B2/example-2: microscope objective, 15 elements, 20 mm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 34

ROWS = [  # radius (0 is flat), thickness, index
    (26.266, 9.0, 1.7495),  # 1
    (120.465, 1.5, 1.5407),
    (17.876, 9.0, None),
    (-36.639, 3.5, 1.816),
    (31.604, 8.0, 1.4978),  # 5
    (-75.627, 0.3, None),
    (40.229, 8.5, 1.4978),
    (-74.995, 0.2, None),
    (36.256, 10.5, 1.4339),
    (-41.499, 1.5, 1.816),  # 10
    (-284.159, 0.2, None),
    (70.031, 7.8, 1.4978),
    (-54.987, 1.2, 1.623),
    (39.999, 7.0, 1.4978),
    (-66.659, 0.2, None),  # 15
    (19.999, 8.0, 1.5691),
    (-49.596, 1.2, 1.734),
    (40.27, 0.2, None),
    (22.0, 4.5, 1.618),
    (35.409, 0.2, None),  # 20
    (8.975, 6.0, 2.001),
    (3.31, 3.0, 1.4585),
    (0.0, 2.57, 1.33),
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

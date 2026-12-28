"""US3902793A/objective-2: microscope objective, 9 elements, 1.83 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.575

ROWS = [  # radius (0 is flat), thickness, index
    (-7.53, 1.8, 1.61328),  # 1
    (6.008, 2.1, 1.74054),
    (-55.43, 14.712, None),
    (22.77, 5.0, 1.48651),
    (-5.889, 1.2, 1.80491),  # 5
    (-26.543, 0.05, None),
    (8.298, 4.65, 1.48651),
    (-8.298, 1.2, 1.80491),
    (-15.779, 0.3, None),
    (6.077, 2.0, 1.78833),  # 10
    (11.255, 0.02, None),
    (2.856, 2.92, 1.96028),
    (1.5, 0.625, 1.517),
    (0.0, 0.3316, 1.515),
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

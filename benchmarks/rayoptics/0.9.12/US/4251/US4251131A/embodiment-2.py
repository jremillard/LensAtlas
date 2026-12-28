"""US4251131A/embodiment-2: microscope objective, 6 elements, 1 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.6

ROWS = [  # radius (0 is flat), thickness, index
    (2.8432, 0.6322, 1.5119),  # 1
    (-1.5089, 0.2075, 1.6393),
    (65.8761, 1.3442, None),
    (1.1232, 0.6258, 1.497),
    (-1.3688, 0.198, 1.71736),  # 5
    (4.5198, 0.0383, None),
    (1.0386, 0.2235, 1.6935),
    (2.5224, 0.0192, None),
    (0.6146, 0.5524, 1.804),
    (1.0271, 0.12478, None),  # 10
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
print(json.dumps(out))

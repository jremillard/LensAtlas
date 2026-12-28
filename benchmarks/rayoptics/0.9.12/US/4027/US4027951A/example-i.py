"""US4027951A/example-i: microscope objective, 6 elements, 67.985 mm, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.8776

ROWS = [  # radius (0 is flat), thickness, index
    (20.38, 3.1, 1.50032),  # 1
    (-18.85, 1.0, 1.7495),
    (-360.0, 0.1, None),
    (12.7, 2.8, 1.51823),
    (54.8, 16.7, None),  # 5
    (-5.487, 0.5, 1.713),
    (16.0, 3.0, 1.74077),
    (-45.0, 13.1, None),
    (600.0, 2.2, 1.58913),
    (-14.8, 5.5, None),  # 10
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

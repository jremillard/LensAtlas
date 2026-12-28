"""US3912378A/lens-2: microscope objective, 10 elements, 1.752 mm, NA 1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.7304

ROWS = [  # radius (0 is flat), thickness, index
    (-4.236, 1.47, 1.57501),  # 1
    (-7.881, 0.98, 1.45609),
    (8.424, 2.3, 1.58875),
    (-6.375, 0.6, 1.0),
    (6.267, 0.5, 1.6134),  # 5
    (3.512, 2.75, 1.43387),
    (-4.535, 0.5, 1.6134),
    (680.93, 0.32, 1.0),
    (3.176, 2.57, 1.43389),
    (-4.695, 0.51, 1.589),  # 10
    (150.1, 0.13, 1.0),
    (1.503, 1.01, 1.48656),
    (2.498, 0.02, 1.0),
    (0.784, 0.83, 1.52542),
    (0.0, 0.1, 1.51502),  # 15
    (0.0, 0.17, 1.523),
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

"""US11067782B2/objective-7: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (17.5338, 3.6715, 1.43875),  # 1
    (139.4376, 0.3159, None),
    (9.9631, 4.2391, 1.43875),
    (16.8587, 2.9663, 1.55836),
    (5.6757, 7.786, None),  # 5
    (-7.5244, 4.608, 1.51633),
    (10.249, 4.8816, 1.43875),
    (-11.9302, 1.6854, None),
    (20.7356, 4.8825, 1.43875),
    (-14.8109, 0.1918, None),  # 10
    (12.6676, 2.9343, 1.43875),
    (97.8095, 0.3242, None),
    (12.9556, 3.6806, 1.43875),
    (-12.5821, 4.4081, 1.6134),
    (10.3274, 3.894, None),  # 15
    (0.0, 0.17, 1.52397),
    (0.0, 0.0, None),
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

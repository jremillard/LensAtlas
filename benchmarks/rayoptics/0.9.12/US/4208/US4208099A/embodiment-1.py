"""US4208099A/embodiment-1: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.217, 0.4765, 1.6134),  # 1
    (-3.3781, 1.0746, 1.783),
    (-2.0982, 3.999, None),
    (3.7586, 0.6402, 1.497),
    (-2.3155, 0.2462, 1.7847),  # 5
    (-75.5106, 0.0345, None),
    (2.6282, 0.9229, 1.497),
    (-1.8391, 0.2997, 1.5213),
    (8.6105, 0.0246, None),
    (1.7302, 0.7229, 1.497),  # 10
    (15.5604, 0.0246, None),
    (1.0336, 1.0847, 1.78472),
    (0.6362, 0.1657, None),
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
out["fg1"] = float(build(ROWS[3:13]).fl_obj)
out["fg2"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))

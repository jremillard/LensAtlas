"""US7646542B2/embodiment-1: microscope objective, 14 elements, 18 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 28.8

ROWS = [  # radius (0 is flat), thickness, index
    (30.4292, 5.5916, 1.673),  # 1
    (0.0, 3.3, 1.51633),
    (52.7292, 0.5298, None),
    (14.2704, 6.8611, 1.43875),
    (28.6362, 2.4, 1.788),  # 5
    (10.6688, 8.7105, None),
    (-15.8401, 2.1, 1.6134),
    (35.4936, 6.337, 1.43875),
    (-17.755, 0.4918, None),
    (21.5268, 8.8294, 1.43875),  # 10
    (-15.6187, 2.3, 1.7725),
    (0.0, 0.4775, None),
    (32.0412, 2.9889, 1.43875),
    (0.0, 1.9779, None),
    (-192.794, 2.4, 1.7725),  # 15
    (28.7977, 7.8237, 1.43875),
    (-21.7103, 0.1139, None),
    (21.451, 4.4184, 1.497),
    (0.0, 0.4246, None),
    (11.3001, 6.1369, 1.603),  # 20
    (8.8338, 0.7875, None),
    (8.0452, 7.7502, 1.7865),
    (7.3878, 1.36681, None),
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

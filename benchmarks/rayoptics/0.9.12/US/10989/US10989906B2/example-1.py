"""US10989906B2/example-1: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.4952

ROWS = [  # radius (0 is flat), thickness, index
    (24.2804, 3.0115, 1.78472),  # 1
    (47.9341, 13.2756, None),
    (28.3335, 1.0272, 1.6398),
    (12.7677, 3.1345, None),
    (13.1581, 6.4123, 1.497),  # 5
    (-20.3492, 8.3922, 1.78472),
    (61.2789, 31.4873, None),
    (-12.121, 3.4473, 1.6398),
    (-96.9333, 13.7561, None),
    (-33.2466, 4.4938, 1.78472),  # 10
    (-25.3688, 0.6925, None),
    (9634.5724, 3.996, 1.78472),
    (-48.5903, 46.15999, None),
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

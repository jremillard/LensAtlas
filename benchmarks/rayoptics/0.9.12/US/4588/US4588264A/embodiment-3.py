"""US4588264A/embodiment-3: microscope objective, 13 elements, 1 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.8

ROWS = [  # radius (0 is flat), thickness, index
    (3.0819, 0.6848, 1.614),  # 1
    (-2.0436, 0.4158, 1.69758),
    (2.0436, 0.5136, None),
    (-1.8403, 1.2717, 1.71356),
    (10.7367, 4.4021, 1.49805),  # 5
    (-3.4756, 0.8755, None),
    (20.4677, 0.3913, 1.48743),
    (4.158, 2.9347, 1.43388),
    (-4.2152, 0.9782, 1.75031),
    (-15.1363, 0.0245, None),  # 10
    (8.608, 2.8858, 1.43388),
    (-4.5979, 1.7951, 1.7571),
    (-10.6872, 0.0245, None),
    (7.1415, 2.1032, 1.6142),
    (-185.0551, 0.0489, None),  # 15
    (3.0604, 2.2108, 1.49805),
    (-21.5169, 0.9196, 1.75471),
    (3.5948, 0.0245, None),
    (1.619, 0.9782, 1.74868),
    (3.082, 0.74011, None),  # 20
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

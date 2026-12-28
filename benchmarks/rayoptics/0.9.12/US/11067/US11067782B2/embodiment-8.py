"""US11067782B2/embodiment-8: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (14.2837, 3.5105, 1.43875),  # 1
    (144.4003, 0.215, None),
    (10.712, 4.1471, 1.43875),
    (-54.2094, 2.8725, 1.51633),
    (5.5953, 5.8224, None),  # 5
    (-8.4458, 5.8284, 1.51633),
    (9.9671, 4.8008, 1.43875),
    (-15.7239, 0.0581, None),
    (17.4232, 4.4162, 1.43875),
    (-15.0797, 0.0001, None),  # 10
    (17.1406, 2.7668, 1.43875),
    (837.7759, 0.0001, None),
    (12.494, 3.5178, 1.43875),
    (-11.7905, 5.8285, 1.55836),
    (10.3542, 3.6982, None),  # 15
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

"""US5798869A/embodiment-2: microscope objective, 12 elements, 5 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius (0 is flat), thickness, index
    (-11.319, 5.0, 1.56384),  # 1
    (16.587, 6.0, 1.68893),
    (-27.454, 12.4, None),
    (-317.805, 1.85, 1.60342),
    (17.27, 6.75, 1.43385),  # 5
    (-13.468, 1.35, 1.60342),
    (-42.87, 0.15, None),
    (28.32, 6.3, 1.43385),
    (-14.419, 1.55, 1.57501),
    (-29.557, 0.1, None),  # 10
    (17.763, 6.5, 1.43385),
    (-27.021, 1.5, 1.62004),
    (-105.261, 0.15, None),
    (8.533, 4.0, 1.43385),
    (24.966, 0.25, None),  # 15
    (5.477, 6.0, 1.77073),
    (1.031, 0.65, 1.51823),
    (0.0, 0.1713, 1.51536),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))

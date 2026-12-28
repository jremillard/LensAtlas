"""US10054779B2/embodiment-2: microscope objective, 11 elements, 27.979 mm, NA 0.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 20.1449

ROWS = [  # radius (0 is flat), thickness, index
    (27.406, 4.0, 1.43985),  # 1
    (98.743, 0.1, None),
    (16.944, 4.0, 1.59667),
    (30.473, 2.0, 1.64132),
    (8.636, 6.0, 1.43985),  # 5
    (41.795, 1.5, None),
    (-45.035, 4.8, 1.77621),
    (-12.531, 3.0, 1.61664),
    (10.799, 2.6, None),
    (60.781, 2.0, 1.64132),  # 10
    (9.286, 7.0, 1.59446),
    (-17.317, 2.0, None),
    (-10.587, 6.0, 1.82017),
    (-12.437, 0.1, None),
    (22.449, 4.0, 1.59446),  # 15
    (-2208.291, 0.1, None),
    (11.02, 4.0, 1.4996),
    (8.993, 14.35219, None),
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

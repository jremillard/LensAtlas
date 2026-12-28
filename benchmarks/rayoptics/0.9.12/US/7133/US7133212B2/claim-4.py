"""US7133212B2/claim-4: immersion microscope objective, 10 elements, 2.61 mm, NA 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here
EPD = 5.217

ROWS = [  # radius (0 is flat), thickness, index
    (4.9403, 4.36, 1.75453),  # 1
    (2.8184, 1.68, None),
    (-3.3497, 11.99, 1.82017),
    (-11.715, 0.12, None),
    (23.714, 1.2, 1.75453),  # 5
    (7.1821, 6.37, 1.43496),
    (-5.8715, 1.11, 1.55099),
    (-13.626, 0.26, None),
    (14.749, 3.92, 1.43985),
    (-16.43, 1.37, 1.64132),  # 10
    (11.465, 6.02, 1.43985),
    (-10.902, 0.05, None),
    (10.145, 3.03, 1.53019),
    (52.33, 0.1, None),
    (5.0845, 4.32, 1.75453),  # 15
    (8.9125, 2.0, 1.33),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
out["bf"] = float(lens.bfl)
print(json.dumps(out))

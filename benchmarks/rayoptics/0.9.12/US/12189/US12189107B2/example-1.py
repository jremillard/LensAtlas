"""US12189107B2/example-1: microscope scan lens, 11 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50535

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 49.6, None),  # 1
    (-24.993, 10.0, 1.5168),
    (-139.937, 10.0, 1.49782),
    (-48.433, 0.2, None),
    (-133.208, 6.55, 1.48749),  # 5
    (-63.122, 0.2, None),
    (183.869, 10.0, 1.49782),
    (-65.464, 2.7, None),
    (162.003, 11.3, 1.456),
    (-53.812, 2.7, 1.720467),  # 10
    (0.0, 0.2, None),
    (67.221, 8.15, 1.59319),
    (-349.437, 0.2, None),
    (49.863, 6.3, 1.808095),
    (400.638, 3.25, 1.738),  # 15
    (25.831, 2.0, None),
    (26.049, 13.65, 1.456),
    (-57.14, 2.25, 1.64),
    (31.799, 30.2711, None),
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

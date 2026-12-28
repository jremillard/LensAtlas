"""US11067782B2/embodiment-4: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.5017, 3.5384, 1.43875),  # 1
    (158.3129, 0.2339, None),
    (10.0404, 4.1801, 1.43875),
    (-87.2733, 2.9098, 1.51633),
    (5.1999, 5.6758, None),  # 5
    (-6.9847, 4.4906, 1.51633),
    (9.318, 4.8135, 1.43875),
    (-12.6359, 1.6895, None),
    (18.5509, 4.4859, 1.43875),
    (-15.2675, 0.193, None),  # 10
    (15.6301, 2.8107, 1.43875),
    (-107.4935, 0.2021, None),
    (11.5383, 3.4864, 1.497),
    (-13.2284, 4.1728, 1.63775),
    (9.2228, 3.6607, None),  # 15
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

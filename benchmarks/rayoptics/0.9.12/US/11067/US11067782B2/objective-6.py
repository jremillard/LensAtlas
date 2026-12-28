"""US11067782B2/objective-6: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (21.183, 3.9959, 1.43875),  # 1
    (229.4554, 0.874, None),
    (10.9548, 4.4284, 1.43875),
    (-46.0411, 3.1779, 1.51633),
    (6.796, 5.6166, None),  # 5
    (-9.024, 5.0342, 1.63775),
    (-20.5437, 3.1612, 1.43875),
    (-11.3777, 3.2449, None),
    (13.9039, 4.6858, 1.43875),
    (-40.5827, 1.2675, None),  # 10
    (16.2391, 2.0818, 1.43875),
    (162.6052, 0.2659, None),
    (9.5985, 3.535, 1.43875),
    (-15.9876, 4.6001, 1.6134),
    (7.4557, 3.2111, None),  # 15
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

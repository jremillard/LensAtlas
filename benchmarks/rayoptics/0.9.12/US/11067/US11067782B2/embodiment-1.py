"""US11067782B2/embodiment-1: microscope objective, 9 elements, 18 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (13.7504, 3.53, 1.43875),  # 1
    (199.538, 0.2264, None),
    (10.1954, 4.17, 1.43875),
    (-70.4239, 2.9001, 1.51633),
    (5.268, 5.7114, None),  # 5
    (-7.2434, 4.4901, 1.51633),
    (9.1339, 4.81, 1.43875),
    (-12.8039, 1.6867, None),
    (18.4565, 4.4811, 1.43875),
    (-14.7946, 0.2005, None),  # 10
    (18.6353, 2.8103, 1.43875),
    (-125.8891, 0.2002, None),
    (10.5755, 3.4801, 1.497),
    (-12.1766, 4.2209, 1.61336),
    (8.3986, 3.7115, None),  # 15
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

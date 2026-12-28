"""US11199687B2/objective-5: microscope objective, 12 elements, 8.9986 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 16.1975

ROWS = [  # radius (0 is flat), thickness, index
    (18.6541, 2.0155, 1.43985),  # 1
    (38.5353, 0.2012, None),
    (9.4344, 3.9492, 1.74341),
    (16.574, 0.9979, 1.77621),
    (6.6741, 5.5547, None),  # 5
    (-8.4946, 1.4815, 1.64132),
    (27.8, 5.2164, 1.49846),
    (-11.2126, 0.789, None),
    (14.461, 6.2785, 1.43985),
    (-12.4281, 1.0, 1.64132),  # 10
    (15.1492, 3.6647, 1.43985),
    (-95.1016, 0.25, None),
    (18.4167, 1.0, 1.64132),
    (8.9286, 7.2559, 1.57098),
    (-33.2321, 0.25, None),  # 15
    (6.7317, 4.728, 1.69841),
    (8.1816, 0.25, None),
    (4.473, 3.836, 1.69841),
    (3.2439, 0.7, None),
    (0.0, 0.17, 1.52626),  # 20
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
out["fg1"] = float(build(ROWS[15:19]).fl_obj)
out["fg2"] = float(build(ROWS[8:15]).fl_obj)
out["fg3"] = float(build(ROWS[0:8]).fl_obj)
print(json.dumps(out))

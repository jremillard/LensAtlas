"""US11048071B2/embodiment-3: microscope objective, 10 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (10.7423, 3.2462, 1.738),  # 1
    (19.5016, 0.1886, None),
    (11.5747, 2.4854, 1.58913),
    (6.1396, 5.0, None),
    (-7.7482, 1.5, 1.63775),  # 5
    (22.0444, 5.3638, 1.43875),
    (-9.85, 0.2448, None),
    (13.3781, 5.1722, 1.43875),
    (-20.0426, 1.5, 1.63775),
    (10.6104, 4.9835, 1.43875),  # 10
    (-38.8862, 4.6645, None),
    (28.081, 3.8574, 1.43875),
    (-23.7065, 0.3283, None),
    (7.7412, 4.0708, 1.43875),
    (21.3731, 0.3439, None),  # 15
    (4.9459, 5.1142, 1.603),
    (3.1485, 1.17, None),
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
out["fg1"] = float(build(ROWS[4:17]).fl_obj)
out["fg2"] = float(build(ROWS[0:4]).fl_obj)
print(json.dumps(out))

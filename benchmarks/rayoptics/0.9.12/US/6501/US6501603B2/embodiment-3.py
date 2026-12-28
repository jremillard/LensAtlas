"""US6501603B2/embodiment-3: microscope objective, 17 elements, 9.006 mm, NA 0.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.9313

ROWS = [  # radius (0 is flat), thickness, index
    (12.3982, 5.15, 1.61293),  # 1
    (-95.8203, 1.75, 1.51633),
    (8.4093, 5.65, None),
    (-8.8733, 1.65, 1.52944),
    (25.6275, 7.05, 1.43875),  # 5
    (-10.9414, 0.12, None),
    (11.8757, 3.3649, 1.497),
    (26.305, 0.25, None),
    (11.5665, 6.3698, 1.43875),
    (-18.1665, 1.5, 1.6134),  # 10
    (6.9886, 6.1162, None),
    (-6.2707, 1.5024, 1.59551),
    (-26.5356, 4.7695, 1.43875),
    (-10.8233, 0.2, None),
    (-30.1344, 4.8264, 1.43875),  # 15
    (-12.1419, 0.12, None),
    (25.4913, 6.5, 1.43875),
    (-17.0397, 1.95, 1.755),
    (-223.7456, 0.12, None),
    (25.3665, 1.95, 1.52944),  # 20
    (11.9889, 6.48, 1.497),
    (-56.1096, 0.12, None),
    (10.9323, 3.15, 1.497),
    (25.5003, 0.2, None),
    (6.5059, 5.7597, 1.755),  # 25
    (2.406, 1.61, 1.45853),
    (0.0, 2.04, 1.333),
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

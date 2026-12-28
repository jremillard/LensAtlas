"""US10330908B2/objective-3: microscope objective, 12 elements, 17.997 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.5964

ROWS = [  # radius (0 is flat), thickness, index
    (28.1744, 25.052, 1.883),  # 1
    (22.0945, 2.266, None),
    (-37.763, 2.0, 1.48749),
    (11.9898, 6.627, None),
    (-10.2741, 2.3, 1.738),  # 5
    (-29.0327, 3.81, 1.804),
    (-15.842, 0.3, None),
    (43.9177, 3.721, 1.63775),
    (37.5691, 6.945, 1.56907),
    (-26.9399, 0.3, None),  # 10
    (115.6453, 5.417, 1.43875),
    (-23.653, 3.5, 1.63775),
    (23.8246, 5.173, 1.497),
    (-69.1963, 0.3, None),
    (40.477, 3.75, 1.63775),  # 15
    (14.2275, 5.916, 1.56907),
    (271.2603, 0.5, None),
    (19.2098, 5.701, 1.883),
    (0.0, 20.0, 1.55),
    (0.0, 0.0, None),  # 20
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
out["fg1"] = float(build(ROWS[7:18]).fl_obj)
out["fg2"] = float(build(ROWS[0:7]).fl_obj)
print(json.dumps(out))

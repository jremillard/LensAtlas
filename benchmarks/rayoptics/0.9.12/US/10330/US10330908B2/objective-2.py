"""US10330908B2/objective-2: microscope objective, 13 elements, 17.983 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.5796

ROWS = [  # radius (0 is flat), thickness, index
    (23.2874, 7.796, 1.88306),  # 1
    (52.8145, 5.979, 1.58916),
    (17.8327, 3.365, None),
    (-51.2154, 2.0, 1.43876),
    (13.5162, 6.441, None),  # 5
    (-12.3661, 2.3, 1.73806),
    (-36.2759, 9.425, 1.88306),
    (-21.5308, 0.625, None),
    (30.3231, 3.65, 1.63779),
    (21.1002, 10.971, 1.49702),  # 10
    (-40.9618, 0.3, None),
    (389.9028, 3.4, 1.63779),
    (19.471, 12.352, 1.43876),
    (-19.8226, 3.5, 1.63779),
    (-141.241, 0.3, None),  # 15
    (30.8376, 3.75, 1.65103),
    (16.9651, 7.571, 1.5691),
    (-228.1039, 0.5, None),
    (25.6332, 11.094, 1.88306),
    (0.0, 19.999, 1.55003),  # 20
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
out["fg2"] = float(build(ROWS[0:15]).fl_obj)
print(json.dumps(out))

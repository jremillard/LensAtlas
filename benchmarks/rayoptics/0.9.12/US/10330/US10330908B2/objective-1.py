"""US10330908B2/objective-1: microscope objective, 14 elements, 17.973 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.5676

ROWS = [  # radius (0 is flat), thickness, index
    (24.5431, 6.47, 1.88306),  # 1
    (76.7834, 7.688, 1.48751),
    (17.7931, 3.305, None),
    (-50.6036, 2.0, 1.49702),
    (14.1712, 5.663, None),  # 5
    (-12.9252, 2.3, 1.73806),
    (-33.8972, 9.626, 1.83486),
    (-22.1524, 0.625, None),
    (32.8164, 3.65, 1.63779),
    (23.0178, 9.876, 1.49702),  # 10
    (-38.097, 0.3, None),
    (-2466.6626, 3.4, 1.63779),
    (22.0851, 11.109, 1.43876),
    (-20.5768, 3.5, 1.63779),
    (-195.3339, 0.3, None),  # 15
    (36.9284, 3.75, 1.63779),
    (20.9961, 6.8, 1.49702),
    (433.328, 0.5, None),
    (65.9654, 2.654, 1.75504),
    (0.0, 0.5, None),  # 20
    (26.0918, 12.912, 1.88306),
    (0.0, 19.999, 1.55003),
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
out["fg1"] = float(build(ROWS[15:21]).fl_obj)
out["fg2"] = float(build(ROWS[0:15]).fl_obj)
print(json.dumps(out))

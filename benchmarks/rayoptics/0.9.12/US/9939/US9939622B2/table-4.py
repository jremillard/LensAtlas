"""US9939622B2/table-4: microscope system, 21 elements, 6.57 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.826

ROWS = [  # radius (0 is flat), thickness, index
    (-58.4345, 3.0, 1.49702),  # 1
    (282.6302, 5.0, 1.88306),
    (-20.0714, 0.1, None),
    (498.9898, 0.8, 1.88306),
    (17.1469, 3.747, None),  # 5
    (-9.1156, 6.0, 1.84676),
    (213.4739, 4.253, 1.49702),
    (-16.5829, 1.264, None),
    (99.5836, 4.799, 1.63779),
    (-24.2617, 1.1, 1.49702),  # 10
    (34.3442, 2.908, None),
    (75.3103, 4.392, 1.84676),
    (-44.9208, 0.1, None),
    (0.0, 30.0, 1.52292),
    (0.0, 0.1, None),  # 15
    (17.4216, 6.0, 1.73806),
    (16.129, 7.413, None),
    (-73.3543, 1.1, 1.74956),
    (22.7869, 1.317, None),
    (32.5169, 11.56, 1.43876),  # 20
    (-200.0, 0.1, None),
    (84.7381, 6.243, 1.43876),
    (-32.2216, 1.1, 1.63779),
    (-60.0663, 0.21, None),
    (39.4928, 14.221, 1.43876),  # 25
    (-20.8827, 1.0, 1.63779),
    (-49.7276, 0.22, None),
    (24.1358, 11.893, 1.43876),
    (-73.8361, 1.0, 1.63779),
    (18.9811, 9.609, 1.43876),  # 30
    (-206.4974, 0.11, None),
    (30.5189, 3.703, 1.49702),
    (126.7745, 0.11, None),
    (26.0, 3.419, 1.88306),
    (33.9927, 0.1, None),  # 35
    (11.7647, 10.915, 1.88306),
    (13.0731, 2.027, None),
    (0.0, 0.15, 1.52103),
    (0.0, -0.61945, None),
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

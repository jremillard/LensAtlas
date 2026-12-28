"""US6501603B2/table-6: microscope objective, 18 elements, 1.8 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius (0 is flat), thickness, index
    (6.1432, 2.0815, 1.74),  # 1
    (-25.6852, 2.7364, 1.58313),
    (3.3003, 1.7, None),
    (-3.4169, 1.1608, 1.6445),
    (35.4066, 5.3014, 1.43875),  # 5
    (-18.5765, 0.1, None),
    (-31.3695, 2.0, 1.43875),
    (-6.9152, 0.1, None),
    (59.3093, 3.0, 1.56907),
    (-4.4863, 2.3354, 1.52944),  # 10
    (8.0724, 1.9, None),
    (-10.3437, 2.5528, 1.52944),
    (9.836, 2.4489, 1.497),
    (-12.8901, 0.14, None),
    (31.573, 6.8471, 1.497),  # 15
    (-5.3255, 1.5345, 1.6445),
    (-39.3953, 0.2, None),
    (15.3028, 5.3317, 1.43875),
    (-10.9749, 1.3099, 1.6134),
    (13.6649, 6.5, 1.497),  # 20
    (-12.811, 0.1, None),
    (16.5586, 2.5, 1.497),
    (236.7024, 0.14, None),
    (10.5617, 2.8793, 1.56907),
    (20.3414, 0.14, None),  # 25
    (4.1722, 5.5029, 1.883),
    (1.9941, 0.25, 1.51633),
    (0.0, 0.14, 1.515),
    (0.0, 0.17, 1.521),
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

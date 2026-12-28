"""US5132845A/embodiment-3: microscope objective, 20 elements, 0.72 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius (0 is flat), thickness, index
    (-26.2158, 1.0, 1.74),  # 1
    (1.8357, 2.2, 1.56907),
    (-2.8023, 0.2, None),
    (-9.5193, 0.8, 1.883),
    (2.7181, 2.0347, None),  # 5
    (93.2491, 1.8, 1.80518),
    (-3.3446, 0.7, 1.6779),
    (3.5099, 2.0, 1.80518),
    (-11.5789, 1.3, None),
    (-3.6078, 0.8, 1.6134),  # 10
    (-9.7428, 2.7, 1.618),
    (-5.6648, 0.9411, None),
    (7.7316, 0.9, 1.6134),
    (4.2571, 1.3977, None),
    (-11.5932, 0.9, 1.74),  # 15
    (9.7984, 2.8, 1.56907),
    (-9.7501, 0.002, None),
    (60.9076, 3.6, 1.56907),
    (-13.6144, 1.0, 1.7185),
    (0.0, 2.3, 1.56907),  # 20
    (-11.4193, 0.1, None),
    (14.2077, 3.0, 1.56907),
    (-10.2836, 1.0, 1.6134),
    (5.4308, 4.4, 1.43875),
    (-21.4182, 0.05, None),  # 25
    (8.2617, 4.5, 1.618),
    (-5.5305, 0.7, 1.6134),
    (-22.4188, 0.1, None),
    (2.6043, 2.7, 1.6779),
    (3.2931, 0.6744, None),  # 30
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

"""US5909319A/embodiment-3: telephoto lens, 14 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 200 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (238.742, 2.5, (1.80454, 39.6)),  # 1
    (85.61, 7.0, (1.49782, 82.6)),
    (-198, 0.3, None),
    (72.2, 6.0, (1.49782, 82.6)),
    (326.39, 6.5, None),  # 5
    (79, 3.1, (1.79631, 40.9)),
    (39.7, 8.8, (1.603, 65.5)),
    (5606.865, 6.7335, None),
    (252.272, 2.0, (1.62041, 60.3)),
    (31.635, 5.0, (1.80411, 46.4)),  # 10
    (65.971, 3.802, None),
    (-126, 1.5, (1.80411, 46.4)),
    (166, 4.4, (1.79504, 28.6)),
    (-66, 1.7, (1.64, 60)),
    (49.358, 2.0, None),  # 15
    (0.0, 42.9932, None),  # 16: stop
    (1040.563, 2.0, (1.68893, 31.2)),
    (66.1, 6.0, (1.62041, 60.3)),
    (-60.023, 46.5, None),
    (-67.7, 2.5, (1.76684, 46.8)),  # 20
    (6038.104, 0.4, None),
    (114.6, 5.0, (1.54814, 45.9)),
    (-143.936, 57.3028, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))

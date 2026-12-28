"""US4792219A/embodiment-3: camera lens, 9 elements, 100 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.7838, 7.7996, (1.6968, 55.52)),  # 1
    (1041.9554, 0.1167, None),
    (42.7287, 14.0103, (1.713, 53.84)),
    (76.1347, 1.211, None),
    (156.5924, 3.822, (1.74, 28.29)),  # 5
    (27.1363, 11.8882, None),
    (0.0, 4.7775, None),  # 7: stop
    (-42.441, 2.1221, (1.56732, 42.83)),
    (-532.6149, 2.0221, None),
    (-112.3871, 4.9997, (1.744, 44.73)),  # 10
    (-63.3587, 0.1667, None),
    (85.563, 4.8331, (1.7725, 49.66)),
    (-153.0026, 0.8888, None),
    (-1087.1052, 2.111, (1.51742, 52.41)),
    (53.3337, 3.6554, None),  # 15
    (105.3986, 3.3331, (1.69895, 30.12)),
    (70.6361, 3.3554, None),
    (70.5272, 8.4995, (1.6516, 58.52)),
    (-118.0057, 44.2864, None),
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

"""US6359739B1/embodiment-5: telephoto lens, 12 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 200 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (114.509, 2.7, (1.80518, 25.4)),  # 1
    (79.018, 3.997, None),
    (134.784, 7.988, (1.497, 81.6)),
    (-170.737, 0.75, None),
    (52.21, 7.976, (1.497, 81.6)),  # 5
    (233.456, 0.2, None),
    (68.399, 2.0, (1.804, 46.6)),
    (36.527, 8.132, (1.48749, 70.2)),
    (155.309, 3.418, None),
    (-1529.582, 1.8, (1.72916, 54.7)),  # 10
    (27.642, 7.228, (1.69895, 30.1)),
    (78.554, 5.794, None),
    (11433.261, 1.85, (1.6968, 55.5)),
    (139.989, 53.409, None),
    (145.763, 9.404, (1.618, 63.4)),  # 15
    (-44.203, 2.0, (1.80518, 25.4)),
    (-69.546, 1.0, None),
    (0.0, 38.984, None),  # 18: stop
    (-62.328, 2.0, (1.48749, 70.2)),
    (48.808, 11.428, None),  # 20
    (62.621, 4.661, (1.7725, 49.6)),
    (230.4, 57.2857, None),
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

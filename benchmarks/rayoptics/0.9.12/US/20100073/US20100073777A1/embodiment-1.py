"""US20100073777A1/embodiment-1: camera lens, 9 elements, 56.36 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 56.36 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.922, 5.5, (1.7725, 49.6)),  # 1
    (328.301, 0.1, None),
    (29.259, 5.16, (1.8061, 40.9)),
    (50.46, 2.66, None),
    (63.688, 1.41, (1.69895, 30.1)),  # 5
    (19.203, 7.49, None),
    (0.0, 2.19, None),  # 7: stop
    (-150, 2.0, (1.58144, 40.7)),
    (0.0, 5.49, None),
    (-19.31, 1.5, (1.76182, 26.5)),  # 10
    (77.297, 9.43, (1.834, 37.2)),
    (-28.608, 0.1, None),
    (-251.725, 3.24, (1.8061, 40.9)),
    (-64, 0.1, None),
    (104, 3.42, (1.5924, 68.3)),  # 15
    (-197.685, 1.0, None),
    (0.0, 3.0, (1.48749, 70.2)),
    (-174.75, 38.7303, None),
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

"""US7715118B2/embodiment-1: camera lens, 9 elements, 34.41 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 34.41 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.593, 3.2, (1.80518, 25.4)),  # 1
    (51.8, 0.44, None),
    (26.8, 1.68, (1.7859, 44.2)),
    (11.117, 11.89, None),
    (41.849, 5.97, (1.7725, 49.6)),  # 5
    (-14.155, 1.3, (1.54814, 45.8)),
    (87.954, 4.005, None),
    (0.0, 4.425, None),  # 8: stop
    (-25.42, 1.2, (1.74077, 27.8)),
    (63.19, 1.2, None),  # 10
    (-76.294, 3.12, (1.62041, 60.3)),
    (-18.874, 0.2, None),
    (46.415, 3.22, (1.741, 52.7)),
    (-46.415, 1.0, None),
    (-265.321, 1.2, (1.7725, 49.6)),  # 15
    (38.543, 0.62, None),
    (61.3, 2.85, (1.54814, 45.8)),
    (-61.3, 38.72, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

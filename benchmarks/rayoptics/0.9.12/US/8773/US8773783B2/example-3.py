"""US8773783B2/example-3: camera lens, 10 elements, 132.3 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 132.3 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (163.099, 5.26, (1.8, 29.8)),  # 1
    (272.833, 3.17, None),
    (59.399, 10.8, (1.59282, 68.6)),
    (177.117, 14.29, None),
    (44.158, 6.47, (1.6968, 55.5)),  # 5
    (94.8, 2.5, (1.63555, 22.7)),
    (541.026, 4.0, (1.80518, 25.4)),
    (32.38, 9.17, None),
    (0.0, 34.35, None),  # 9: stop
    (-36.014, 2.5, (1.69895, 30.1)),  # 10
    (-160.612, 2.52, None),
    (-72.736, 7.97, (1.83481, 42.7)),
    (-41.856, 0.15, None),
    (105.321, 6.96, (1.7725, 49.6)),
    (-194.34, 1.5, None),  # 15
    (-2009.882, 2.5, (1.48749, 70.2)),
    (68.03, 5.33, (1.834, 37.2)),
    (136.664, 43.23, None),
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

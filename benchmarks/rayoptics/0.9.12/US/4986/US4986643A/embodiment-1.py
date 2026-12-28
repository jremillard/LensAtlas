"""US4986643A/embodiment-1: telephoto lens, 9 elements, 105 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 105 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (89.135, 4.3, (1.6968, 55.6)),  # 1
    (-825.458, 0.2, None),
    (34.325, 6.0, (1.6968, 55.6)),
    (84.778, 2.0, None),
    (177.749, 2.0, (1.62588, 35.7)),  # 5
    (26.811, 21.92, None),
    (0.0, 7.683, None),  # 7: stop
    (-30.223, 2.0, (1.64831, 33.7)),
    (-2217.934, 7.5, (1.6935, 53.7)),
    (-38.62, 0.2, None),  # 10
    (637.422, 4.3, (1.72, 50.2)),
    (-68.917, 3.331, None),
    (-91.534, 3.5, (1.80458, 25.5)),
    (-57.798, 13.03, None),
    (-43.991, 2.0, (1.79631, 40.9)),  # 15
    (79.429, 1.5, None),
    (80.085, 4.5, (1.74443, 49.5)),
    (-111.511, 42.154, None),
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

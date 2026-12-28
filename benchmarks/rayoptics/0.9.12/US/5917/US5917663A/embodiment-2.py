"""US5917663A/embodiment-2: camera lens, 8 elements, 28.61 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.61 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.5, 3.5, (1.67003, 47.07)),  # 1
    (118.3, 0.1, None),
    (36.9, 1.5, (1.5168, 64.1)),
    (15.4, 4.0, None),
    (28.2, 1.5, (1.5168, 64.1)),  # 5
    (15.13, 14.4, None),
    (28.6, 4.4, (1.66755, 41.96)),
    (0.0, 1.35, None),
    (0.0, 4.0, (1.62041, 60.14)),
    (-33.97, 1.0, None),  # 10
    (0.0, 4.3, None),  # 11: stop
    (-20.8, 2.55, (1.7552, 27.61)),
    (53.18, 1.0, None),
    (-46.001, 3.1, (1.67025, 57.53)),
    (-17.9, 0.1, None),  # 15
    (109.097, 3.5, (1.67025, 57.53)),
    (-34.8, 38.9793, None),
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

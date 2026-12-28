"""US7889433B2/example-1: microscope objective, 16 elements, 3.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.761, 3.7, (1.57501, 41.5)),  # 1: stop
    (-36.446, 4.4, (1.603, 65.4)),
    (4.496, 2.9, None),
    (-3.708, 4.6, (1.64, 60.1)),
    (28.987, 5.9, (1.49782, 82.5)),  # 5
    (-7.409, 0.2, None),
    (-46.225, 1.0, (1.816, 46.6)),
    (13.585, 4.5, (1.43385, 95.2)),
    (-20.792, 1.1, (1.816, 46.6)),
    (-27.985, 0.6, None),  # 10
    (26.536, 6.9, (1.43385, 95.2)),
    (-11.17, 1.2, (1.755, 52.3)),
    (-17.111, 0.2, None),
    (13.417, 9.05, (1.43385, 95.2)),
    (-17.16, 1.0, (1.816, 46.6)),  # 15
    (636.078, 0.2, None),
    (11.96, 8.85, (1.49782, 82.5)),
    (-13.457, 1.0, (1.51742, 52.4)),
    (63.897, 0.15, None),
    (6.681, 2.75, (1.5924, 68.3)),  # 20
    (12.431, 0.1, None),
    (2.921, 2.82, (1.83481, 42.7)),
    (1.051, 0.63, (1.4585, 67.8)),
    (10, 0.3026, None),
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

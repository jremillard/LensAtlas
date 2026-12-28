"""US3514185A/table-1: microscope objective, 9 elements, 8.142 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.142 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.4213, 2.89, (1.79631, 40.9)),  # 1: stop
    (-33.6828, 1.47, None),
    (-12.2654, 1.3, (1.7495, 35)),
    (8.1872, 2.9, None),
    (-8.9307, 2.42, (1.80518, 25.5)),  # 5
    (35.9346, 0.41, None),
    (-86.5722, 1.99, (1.713, 53.9)),
    (-10.65, 0.05, None),
    (21.8695, 1.29, (1.80518, 25.5)),
    (10.4, 2.76, (1.79668, 45.3)),  # 10
    (-25.7478, 0.64, None),
    (13.5484, 3.5, (1.713, 53.9)),
    (-464.2827, 0.69, None),
    (8.6654, 2.17, (1.43386, 94.9)),
    (-11.0132, 1.15, (1.44628, 67.2)),  # 15
    (46.9514, 4.6078, None),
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

"""US4241983A/example-1: telephoto lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.936, 3.7, (1.43387, 95.1)),  # 1
    (-38.78, 3.13, None),
    (-32.562, 1.1, (1.7859, 44.2)),
    (-202.835, 3.92, None),
    (38.098, 2.6, (1.497, 81.6)),  # 5
    (-82.648, 9.33, None),
    (0.0, 8.0, None),  # 7: stop
    (10.555, 1.0, (1.58913, 61.1)),
    (9.509, 2.54, None),
    (44.376, 1.1, (1.7552, 27.5)),  # 10
    (286.858, 0.6, (1.713, 53.9)),
    (21.058, 45.7268, None),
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

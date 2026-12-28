"""US3827781A/example-1: camera lens, 6 elements, 100 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.684, 2.504, (1.48749, 70.1)),  # 1
    (-86.122, 5.587, None),
    (-76.806, 1.002, (1.80452, 39.6)),
    (189.665, 0.2, None),
    (23.362, 2.337, (1.48749, 70.1)),  # 5
    (-54.291, 0.835, (1.6134, 43.8)),
    (61.567, 18.31, None),
    (0.0, 15.333, None),  # 8: stop
    (-12.274, 0.584, (1.713, 54)),
    (42.912, 1.002, (1.69895, 30.1)),  # 10
    (-24.038, 22.37, None),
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

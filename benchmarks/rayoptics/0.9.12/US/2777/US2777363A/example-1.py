"""US2777363A/example-1: camera lens, 5 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.672, 12.737, (1.61995, 60.5)),  # 1
    (324.885, 0.291, None),
    (46.086, 18.633, (1.6045, 60.5)),
    (29.135, 12.82, None),
    (0.0, 7.996, None),  # 5: stop
    (-46.304, 4.075, (1.6722, 32.2)),
    (46.304, 32.097, (1.6642, 56.2)),
    (-64.668, 0.727, None),
    (98.579, 22.854, (1.61995, 60.5)),
    (-139.126, 64.3359, None),  # 10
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

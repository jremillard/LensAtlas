"""US2012822A/example-1: camera lens, 5 elements, 1 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.2147, 0.0881, (1.6135, 59.4)),  # 1
    (3.107, 0.005, None),
    (0.7327, 0.0838, (1.6135, 59.4)),
    (1.1855, 0.005, None),
    (0.5042, 0.337, (1.6062, 59.8)),  # 5
    (-1.0516, 0.0339, (1.6945, 30.7)),
    (0.2903, 0.2174, None),
    (0.0, 0.012, None),  # 8: stop
    (0.5939, 0.1372, (1.6135, 59.4)),
    (-1.9062, 0.3218, None),  # 10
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

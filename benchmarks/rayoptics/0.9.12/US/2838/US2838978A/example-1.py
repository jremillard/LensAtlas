"""US2838978A/example-1: camera lens, 4 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.379, 0.097, (1.6583, 57.3)),  # 1
    (9.205, 0.072, None),
    (-0.741, 0.027, (1.593, 34.3)),
    (0.31, 0.04, None),
    (0.0, 0.021, None),  # 5: stop
    (0.0, 0.021, (1.5111, 60.6)),
    (0.348, 0.136, (1.691, 54.8)),
    (-0.549, 0.7908, None),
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

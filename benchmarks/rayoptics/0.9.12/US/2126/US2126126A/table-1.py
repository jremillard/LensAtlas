"""US2126126A/table-1: fisheye lens, 4 elements, 100 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 100 / 8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 6.55, (1.62313, 57)),  # 1
    (215.58, 110.28, None),
    (0.0, 2.36, None),  # 3: stop
    (-42.7, 6.81, (1.51746, 58.9)),
    (-21.2, 1.31, None),  # 5
    (-16.15, 2.99, (1.55088, 49.6)),
    (100.88, 6.42, (1.60284, 60.6)),
    (-23.08, 157.8809, None),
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

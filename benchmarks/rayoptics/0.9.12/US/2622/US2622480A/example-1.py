"""US2622480A/example-1: camera lens, 6 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.88, 5.99, (1.691, 54.8)),  # 1
    (103.46, 0.57, None),
    (30.46, 11.12, (1.6645, 35.8)),
    (-94.08, 1.71, (1.7387, 28.3)),
    (25.18, 6.13, None),  # 5
    (0.0, 4.28, (1.5014, 56.5)),  # 6: stop
    (33.5, 34.93, (1.691, 54.8)),
    (-57.2, 3.14, None),
    (-36.07, 6.42, (1.5163, 60.6)),
    (-114.25, 44.9724, None),  # 10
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

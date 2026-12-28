"""US2622478A/example-1: camera lens, 7 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.15, 14.5, (1.69112, 54.8)),  # 1
    (-305.2, 0.4, None),
    (-267.54, 5.3, (1.65017, 33.7)),
    (99.67, 0.2, None),
    (37.18, 6.6, (1.69112, 54.8)),  # 5
    (68.86, 4.4, (1.54814, 45.9)),
    (24.09, 9.9, None),
    (0.0, 9.0, None),  # 8: stop
    (-32.36, 3.6, (1.58217, 38)),
    (119.76, 9.3, (1.69112, 54.8)),  # 10
    (-51.45, 2.0, None),
    (275.26, 6.0, (1.69112, 54.8)),
    (-95.62, 56.9082, None),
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

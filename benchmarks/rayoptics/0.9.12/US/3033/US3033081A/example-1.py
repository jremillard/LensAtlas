"""US3033081A/example-1: telephoto lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.61183, 0.07492, (1.62041, 60.3)),  # 1
    (7.46413, 0.00085, None),
    (0.34634, 0.05623, (1.62041, 60.3)),
    (0.65803, 0.04023, None),
    (0.70437, 0.14808, (1.51009, 63.4)),  # 5
    (-2.51018, 0.01339, (1.72825, 28.3)),
    (0.22914, 0.1112, None),
    (0.0, 0.11003, None),  # 8: stop
    (0.72151, 0.02677, (1.7234, 38)),
    (0.29815, 0.08923, (1.72825, 28.3)),  # 10
    (4.53777, 0.31813, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

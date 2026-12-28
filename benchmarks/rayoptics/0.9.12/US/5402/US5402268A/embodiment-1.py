"""US5402268A/embodiment-1: telephoto lens, 13 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 200 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (197.971, 2.5, (1.80384, 33.9)),  # 1
    (85.604, 7.0, (1.49782, 82.6)),
    (-206.085, 0.3, None),
    (71.626, 6.0, (1.49782, 82.6)),
    (432.817, 6.64, None),  # 5
    (79.137, 2.5, (1.79631, 40.9)),
    (39.959, 8.8, (1.60311, 60.7)),
    (484.258, 5.14, None),
    (196.475, 2.0, (1.6228, 57)),
    (31.414, 5.0, (1.80384, 33.9)),  # 10
    (62.33, 3.7, None),
    (-105.523, 4.0, (1.80518, 25.4)),
    (-59.02, 2.0, (1.62041, 60.1)),
    (49.151, 45.12, None),
    (0.0, 0.0, None),  # 15: stop
    (1213.454, 2.0, (1.68893, 31.1)),
    (69.615, 6.0, (1.62041, 60.1)),
    (-59.143, 46.5, None),
    (-72.715, 2.5, (1.77279, 49.4)),
    (-436.246, 0.4, None),  # 20
    (86.92, 6.0, (1.54814, 45.9)),
    (815.561, 58.9638, None),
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

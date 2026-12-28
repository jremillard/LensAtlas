"""US2206155A/example-1: microscope objective, 7 elements, 5.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.04 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.3, 3.6, (1.5163, 64)),  # 1: stop
    (-5.4, 0.7, None),
    (9.7, 3.0, (1.516, 56.8)),
    (-5.9, 1.0, (1.6477, 33.9)),
    (40, 10.9, None),  # 5
    (7.2, 1.8, (1.4645, 65.7)),
    (-16.3, 1.05, (1.7174, 29.5)),
    (-695, 0.2, None),
    (4, 1.1, (1.5163, 64)),
    (17.6, 0.05, None),  # 10
    (2.11, 1.5, (1.5264, 60.1)),
    (1.86, 1.3823, None),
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

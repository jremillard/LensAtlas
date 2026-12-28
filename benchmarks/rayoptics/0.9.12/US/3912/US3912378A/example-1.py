"""US3912378A/example-1: microscope objective, 10 elements, 1.753 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.753 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.239, 1.47, (1.56444, 43.78)),  # 1: stop
    (-7.328, 0.98, (1.45609, 58.4)),
    (7.852, 2.29, (1.57957, 53.75)),
    (-6.435, 0.62, None),
    (6.645, 0.5, (1.6134, 45.84)),  # 5
    (3.518, 2.75, (1.43389, 95.2)),
    (-4.68, 0.5, (1.6134, 43.84)),
    (-59.153, 0.32, None),
    (3.2, 2.57, (1.43389, 95.2)),
    (-4.75, 0.51, (1.58904, 53.33)),  # 10
    (180.954, 0.13, None),
    (1.415, 0.98, (1.43389, 95.2)),
    (2.249, 0.025, None),
    (0.785, 0.82, (1.52542, 64.55)),
    (0.0, 0.1732, None),  # 15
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

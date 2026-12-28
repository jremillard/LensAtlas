"""US4545654A/example-5: telephoto lens, 8 elements, 100 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 100 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.602, 4.952, (1.48749, 70.1)),  # 1: stop
    (-140.306, 0.383, None),
    (40.431, 6.138, (1.497, 81.6)),
    (-103.959, 0.554, None),
    (-96.691, 2.423, (1.7432, 49.3)),  # 5
    (31.576, 0.51, None),
    (29.917, 5.462, (1.497, 81.6)),
    (-1171.904, 12.459, None),
    (-60.204, 1.469, (1.8061, 40.9)),
    (136.017, 5.446, None),  # 10
    (-120.408, 1.76, (1.72151, 29.2)),
    (-39.924, 11.883, None),
    (25.068, 1.656, (1.6935, 53.2)),
    (75.232, 6.319, None),
    (29.476, 1.148, (1.65844, 50.9)),  # 15
    (12.495, 30.1772, None),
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

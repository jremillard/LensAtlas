"""US6519092B2/embodiment-1: microscope objective, 16 elements, 3.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.172, 3.0, (1.80518, 25.46)),  # 1: stop
    (204.674, 2.6, (1.8044, 39.59)),
    (4.801, 3.4, None),
    (-4.823, 5.0, (1.8044, 39.59)),
    (238.404, 5.2, (1.56907, 71.3)),  # 5
    (-8.784, 0.15, None),
    (-25.246, 1.0, (1.52682, 51.35)),
    (48.478, 6.3, (1.43385, 95.25)),
    (-11.816, 1.6, (1.61266, 44.41)),
    (-18.671, 0.1, None),  # 10
    (28.664, 8.0, (1.43385, 95.25)),
    (-14.802, 1.1, (1.61266, 44.41)),
    (-47.671, 0.15, None),
    (16.266, 9.4, (1.43385, 95.25)),
    (-20.048, 1.0, (1.61266, 44.41)),  # 15
    (84.754, 0.15, None),
    (13.453, 6.8, (1.56907, 71.3)),
    (-34.23, 1.0, (1.60342, 38.03)),
    (27.891, 0.1, None),
    (7.247, 3.75, (1.56907, 71.3)),  # 20
    (13.716, 0.1, None),
    (3.716, 3.6, (2.02204, 29.06)),
    (1.332, 0.65, (1.51823, 58.9)),
    (0.0, 0.2107, None),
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

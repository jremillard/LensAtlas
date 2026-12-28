"""US5638213A/embodiment-1: eyepiece, 7 elements, 12 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-30.159, 3.5, (1.6204, 60.1)),  # 1: stop
    (-16.987, 0.2, None),
    (579.75, 5.1, (1.6204, 60.1)),
    (-29.161, 0.2, None),
    (49.681, 9.0, (1.6204, 60.1)),  # 5
    (-21.365, 2.0, (1.8052, 25.3)),
    (-259.182, 0.2, None),
    (27.845, 4.2, (1.713, 53.9)),
    (101.559, 23.206, None),
    (-169.503, 1.5, (1.5168, 64.1)),  # 10
    (13.04, 2.5, (1.7552, 27.6)),
    (20.994, -12.7391, None),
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

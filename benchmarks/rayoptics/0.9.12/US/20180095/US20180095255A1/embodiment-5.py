"""US20180095255A1/embodiment-5: camera lens, 9 elements, -71.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = -71.77 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.109, 1.0, (1.816, 46.62)),  # 1: stop
    (20.128, 10.04, (1.54814, 45.79)),
    (-45.667, 1.62, None),
    (-47.041, 1.0, (1.755, 52.32)),
    (24.452, 6.39, (1.66565, 35.64)),  # 5
    (-61.41, 12.01, None),
    (-50.454, 1.4, (2.00069, 25.46)),
    (104.651, 8.89, (1.6546, 37.95)),
    (-24.422, 0.25, None),
    (-38.12, 1.2, (1.59282, 68.63)),  # 10
    (53.263, 0.25, None),
    (38.981, 10.44, (1.48749, 70.23)),
    (-30.52, 1.7, (1.59282, 68.63)),
    (-455.01, -98.1668, None),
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

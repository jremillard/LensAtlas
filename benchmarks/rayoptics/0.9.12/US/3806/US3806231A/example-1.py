"""US3806231A/example-1: microscope objective, 9 elements, 5.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.61, 1.24, (1.48656, 84.5)),  # 1: stop
    (-12.91, 0.16, None),
    (4.52, 2.7, (1.618, 63.4)),
    (2.463, 1.53, None),
    (-2.656, 3.4, (1.6727, 32.1)),  # 5
    (9.46, 3.5, (1.48656, 84.5)),
    (-6.16, 0.2, None),
    (35.78, 0.64, (1.6134, 43.8)),
    (9.49, 2.11, (1.43389, 95.2)),
    (-10.93, 0.13, None),  # 10
    (9.83, 1.3, (1.43389, 95.2)),
    (-39.51, 0.2, None),
    (16.42, 1.2, (1.48656, 84.5)),
    (-25.05, 0.2, None),
    (4.74, 1.8, (1.56384, 60.7)),  # 15
    (7.65, 3.7465, None),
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

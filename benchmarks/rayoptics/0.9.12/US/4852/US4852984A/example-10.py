"""US4852984A/example-10: telephoto lens, 10 elements, 295 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 295 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (182.888, 30.0, (1.43387, 95.1)),  # 1
    (-475.747, 1.08, None),
    (123.033, 19.8, (1.43387, 95.1)),
    (350.757, 10.2, None),
    (-744.375, 7.05, (1.65412, 39.7)),  # 5
    (239.522, 22.0, None),
    (98.022, 23.33, (1.497, 81.6)),
    (611.425, 0.75, None),
    (64.443, 6.75, (1.6968, 55.5)),
    (49.038, 31.5, None),  # 10
    (4164.527, 9.0, (1.84666, 23.9)),
    (-184.043, 3.75, (1.6134, 43.8)),
    (73.948, 54.3, None),
    (-47.659, 6.6, (1.65412, 39.7)),  # 14: stop
    (-223.545, 12.74, (1.618, 63.4)),  # 15
    (-56.561, 0.23, None),
    (124.338, 8.25, (1.618, 63.4)),
    (-388.653, 90.8742, None),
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

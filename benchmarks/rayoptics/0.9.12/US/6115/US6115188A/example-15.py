"""US6115188A/example-15: telephoto lens, 15 elements, 589.1 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 589.1 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (248.202, 20.0, (1.496999, 81.6)),  # 1
    (-498.43, 41.18, None),
    (167.006, 13.8, (1.496999, 81.6)),
    (-9370.595, 3.95, None),
    (-423.56, 6.0, (1.834807, 42.7)),  # 5
    (267.381, 55.58, None),
    (143.102, 16.0, (1.43387, 95.1)),
    (-431.781, 19.02, None),
    (61.131, 8.0, (1.51633, 64.2)),
    (51.651, 24.07, None),  # 10
    (444.828, 5.0, (1.805181, 25.4)),
    (-175.088, 3.0, (1.834807, 42.7)),
    (109.777, 78.36, None),
    (0.0, 3.0, None),  # 14: stop
    (110.947, 2.0, (1.805177, 25.4)),  # 15
    (43.577, 7.0, (1.638539, 55.4)),
    (-252.266, 1.5, None),
    (99.592, 4.5, (1.805181, 25.4)),
    (-196.139, 2.0, (1.58913, 61.2)),
    (42.436, 5.64, None),  # 20
    (-97.387, 2.0, (1.772499, 49.6)),
    (91.771, 3.5, None),
    (99.542, 8.0, (1.647689, 33.8)),
    (-56.012, 2.0, (1.805177, 25.4)),
    (-669.242, 5.0, None),  # 25
    (99.606, 5.0, (1.581439, 40.8)),
    (-224.105, 30.0, None),
    (0.0, 20.0, None),
    (0.0, 2.0, (1.51633, 64.2)),
    (0.0, 68.3244, None),  # 30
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

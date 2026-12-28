"""US8379316B2/example-2: projection lens, 17 elements, 1.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.8 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.4301, 0.3625, (1.713, 53.9)),  # 1
    (15.6711, 0.0085, None),
    (3.1397, 0.1108, (1.497, 81.6)),
    (1.5155, 0.4185, None),
    (13.3186, 0.0959, (1.80809, 22.8)),  # 5
    (1.8999, 0.3965, None),
    (-7.1134, 0.0937, (1.618, 63.3)),
    (2.3527, 0.4649, None),
    (-4.9059, 0.1917, (1.801, 35)),
    (-1.9268, 0.0044, None),  # 10
    (-1.8949, 0.0896, (1.48749, 70.2)),
    (3.9722, 0.0259, None),
    (3.0321, 0.1783, (1.72916, 54.7)),
    (25.1959, 0.0837, None),
    (5.2717, 0.0746, (1.480012, 65.6)),  # 15
    (2.8608, 0.0875, None),
    (3.8337, 0.1858, (1.772253, 38.1)),
    (-12.1234, 0.4488, None),
    (5.9784, 0.1827, (1.43875, 94.9)),
    (-5.6882, 1.7664, None),  # 20
    (0.0, 1.06, None),  # 21: stop
    (-1.1686, 0.0626, (1.707005, 34)),
    (-1.9278, 0.054, None),
    (-4.2446, 0.1381, (1.648611, 58)),
    (-1.613, 0.0342, None),  # 25
    (-13.1394, 0.1647, (1.497, 81.6)),
    (-1.8797, 0.0291, None),
    (-2.3741, 0.0537, (1.804, 46.6)),
    (2.8444, 0.1319, None),
    (3.5115, 0.2379, (1.43875, 94.9)),  # 30
    (-4.0695, 0.0211, None),
    (7.623, 0.2325, (1.497, 81.6)),
    (-3.1181, 1.8324, None),
    (3.151, 0.1947, (1.587712, 61.3)),
    (-601.6892, 0.3593, None),  # 35
    (0.0, 3.0, (1.51633, 64.1)),
    (0.0, 0.0001, None),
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

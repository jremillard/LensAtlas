"""US7218457B2/example-3: camera lens, 14 elements, 104 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 104 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.481, 4.8268, (1.7725, 49.61)),  # 1
    (-190.5454, 0.2, None),
    (49.725, 5.0443, (1.61272, 58.75)),
    (328.1282, 3.2512, None),
    (-301.4048, 1.3, (1.71736, 29.52)),  # 5
    (36.6648, 0.2601, None),
    (39.1876, 5.0203, (1.7725, 49.61)),
    (0.0, 3.0, None),
    (-184.4593, 1.1, (1.58267, 46.43)),
    (27.3895, 4.0524, None),  # 10
    (-173.3863, 1.2519, (1.53172, 48.87)),
    (26.3938, 4.0212, (1.80518, 25.43)),
    (89.6909, 21.449, None),
    (0.0, 16.9521, None),  # 14: stop
    (0.0, 0.0, None),  # 15
    (114.4253, 3.0007, (1.497, 81.61)),
    (-114.4253, 0.15, None),
    (52.1409, 1.1283, (1.84666, 23.78)),
    (26.564, 6.9913, (1.62041, 60.29)),
    (-77.9021, 2.0, None),  # 20
    (754.4676, 1.1, (1.8061, 40.94)),
    (21.4197, 4.805, (1.80518, 25.43)),
    (37.4268, 8.821, None),
    (-27.164, 1.1, (1.51823, 58.96)),
    (-51.22, 0.15, None),  # 25
    (88.6706, 4.9019, (1.7859, 44.2)),
    (-88.6706, 53.12017, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

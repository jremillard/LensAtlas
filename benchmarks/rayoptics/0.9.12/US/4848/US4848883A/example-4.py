"""US4848883A/example-4: telephoto lens, 17 elements, 600 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 600 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (142.892, 14.0, (1.48749, 70.2)),  # 1
    (889.737, 0.5, None),
    (321.865, 5.6, (1.68893, 31.1)),
    (155.622, 2.4, None),
    (137.792, 13.1, (1.497, 81.6)),  # 5
    (2243.061, 67.9, None),
    (-282.635, 4.2, (1.7725, 49.6)),
    (140.358, 3.5, None),
    (216.567, 8.0, (1.68893, 31.1)),
    (-1022.29, 34.78, None),  # 10
    (-493.685, 6.8, (1.497, 81.6)),
    (-152.657, 0.1, None),
    (96.269, 9.7, (1.497, 81.6)),
    (3071.999, 2.1, None),
    (-340.351, 3.6, (1.68893, 31.1)),  # 15
    (3882.868, 39.95, None),
    (-5180.327, 5.4, (1.80518, 25.4)),
    (-64.294, 2.3, (1.6968, 55.5)),
    (74.441, 4.8, None),
    (-67.581, 2.1, (1.72916, 54.7)),  # 20
    (6659.197, 0.98, None),
    (155.984, 8.2, (1.48749, 70.2)),
    (-46.078, 2.4, (1.68893, 31.1)),
    (-89.421, 29.13, None),
    (66.696, 4.7, (1.497, 81.6)),  # 25
    (167.342, 7.0, None),
    (0.0, 78.92, None),  # 27: stop
    (78.159, 4.8, (1.61484, 51.2)),
    (-191.355, 8.0, None),
    (-62.59, 1.8, (1.79952, 42.2)),  # 30
    (63.565, 0.3, None),
    (55.289, 5.0, (1.62588, 35.7)),
    (2697.022, 87.2975, None),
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

"""US5572276A/embodiment-5: camera lens, 16 elements, 81.62 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 81.62 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (108.664, 5.11, (1.6968, 55.5)),  # 1
    (186.977, 0.2, None),
    (142.5, 3.0, (1.80518, 25.4)),
    (79.717, 15.03, None),
    (90.458, 10.27, (1.497, 81.6)),  # 5
    (-800, 0.2, None),
    (93.5, 8.38, (1.497, 81.6)),
    (1751.974, 2.8, None),
    (1123.68, 1.8, (1.60311, 60.7)),
    (43.3, 6.78, None),  # 10
    (-83.29, 1.8, (1.6968, 55.5)),
    (45.57, 7.62, (1.80518, 25.4)),
    (-238.573, 2.06, None),
    (-73.562, 1.8, (1.8061, 40.9)),
    (0.0, 33.1, None),  # 15
    (1500, 4.58, (1.6968, 55.5)),
    (-79.199, 0.1, None),
    (74.215, 7.85, (1.48749, 70.2)),
    (-74.215, 2.0, (1.76182, 26.5)),
    (-512, 8.84, None),  # 20
    (45.47, 5.1, (1.497, 81.6)),
    (156, 0.1, None),
    (34.619, 5.65, (1.48749, 70.2)),
    (70, 3.0, (1.6425, 58.4)),
    (44.7, 7.5, None),  # 25
    (0.0, 3.88, None),  # 26: stop
    (53.554, 2.0, (1.83481, 42.7)),
    (23.86, 28.9, None),
    (48, 5.4, (1.48749, 70.2)),
    (737.998, 48.6256, None),  # 30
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

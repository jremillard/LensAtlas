"""US10048474B2/example-1: camera lens, 13 elements, 60.72 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 60.72 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.917, 4.5, (1.71819, 48.99)),  # 1
    (-74.106, 0.1, None),
    (36.34, 3.9, (1.71717, 55.11)),
    (263.105, 1.31, None),
    (-98.543, 1.6, (1.84666, 23.78)),  # 5
    (91.577, 0.1, None),
    (31.563, 3.86, (1.497, 81.54)),
    (0.0, 2.0, None),
    (145.625, 1.2, (1.83632, 37.52)),
    (19.317, 2.72, None),  # 10
    (-58.516, 1.2, (1.7482, 49.61)),
    (19.221, 3.59, (1.84666, 23.78)),
    (0.0, 13.11, None),
    (0.0, 15.05, None),  # 14: stop
    (74.677, 3.01, (1.69471, 55.93)),  # 15
    (-35.826, 0.1, None),
    (40.656, 4.0, (1.71828, 55.07)),
    (-28.582, 1.2, (1.84666, 23.78)),
    (222.947, 4.65, None),
    (-341.916, 1.2, (1.55368, 63.72)),  # 20
    (43.767, 6.43, None),
    (-27.685, 1.2, (1.70567, 55.52)),
    (50, 3.15, (1.76659, 28.36)),
    (-47.066, 19.4, None),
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

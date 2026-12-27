"""US8233223B2/table-12: telephoto lens, 13 elements, 292 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 292 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (112.353, 20.16, (1.497, 81.6)),  # 1
    (-613.884, 0.5, None),
    (131.249, 11.12, (1.456, 90.3)),
    (423.03, 4.39, None),
    (-739.986, 4.6, (1.8061, 40.7)),  # 5
    (417.289, 31.45, None),
    (84.948, 3.6, (1.74265, 46.6)),
    (44.16, 15.93, (1.497, 81.6)),
    (198.702, 20.27, None),
    (227.202, 4.3, (1.80518, 25.5)),  # 10
    (-181.577, 2.3, (1.883, 40.8)),
    (74.365, 43.23, None),
    (0.0, 8.0, None),  # 13: stop
    (118.788, 4.82, (1.84536, 26)),
    (-63.528, 2.5, (1.69915, 32.9)),  # 15
    (58.76, 6.45, None),
    (-92.71, 1.5, (1.4875, 70.4)),
    (87.412, 5.89, None),
    (125.439, 7.19, (1.83821, 37.9)),
    (-43.728, 1.7, (1.83916, 23.9)),  # 20
    (-209.425, 0.8, None),
    (66.167, 5.83, (1.497, 81.6)),
    (360.486, 4.0, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 72.51, None),  # 25
]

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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

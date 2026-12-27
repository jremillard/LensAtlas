"""US8233223B2/table-8: telephoto lens, 13 elements, 292 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 292 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (112.178, 20.69, (1.497, 81.6)),  # 1
    (-574.159, 0.5, None),
    (132.994, 11.27, (1.43384, 95.2)),
    (413.831, 4.62, None),
    (-632.93, 4.6, (1.8061, 40.7)),  # 5
    (471.546, 31.69, None),
    (84.14, 3.6, (1.74068, 46.7)),
    (44.135, 15.45, (1.497, 81.6)),
    (198.102, 20.48, None),
    (232.554, 4.3, (1.80518, 25.5)),  # 10
    (-182.639, 2.3, (1.883, 40.8)),
    (74.897, 42.17, None),
    (0.0, 8.0, None),  # 13: stop
    (119.715, 4.84, (1.84541, 27)),
    (-63.058, 2.67, (1.69958, 34.2)),  # 15
    (59.449, 7.11, None),
    (-92.408, 1.5, (1.49, 70.1)),
    (87.06, 5.37, None),
    (130.295, 7.13, (1.83954, 37.9)),
    (-42.709, 1.7, (1.83498, 24)),  # 20
    (-197.835, 0.8, None),
    (63.883, 5.52, (1.497, 81.6)),
    (291.663, 4.11, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 72.61, None),  # 25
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

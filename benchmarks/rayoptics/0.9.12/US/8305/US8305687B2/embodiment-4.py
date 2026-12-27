"""US8305687B2/embodiment-4: camera lens, 19 elements, 72.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 72.2 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (209.823, 2.2, (1.7725, 49.6)),  # 1
    (66.629, 12.0, (1.48749, 70.4)),
    (1132.635, 0.1, None),
    (67.779, 9.0, (1.497, 81.6)),
    (191.831, 13.023, None),  # 5
    (75.511, 2.5, (1.7552, 27.5)),
    (54.624, 1.842, None),
    (63.569, 11.5, (1.62299, 58.1)),
    (0.0, 2.52, None),
    (0.0, 1.5, (1.72825, 28.3)),  # 10
    (30.454, 6.933, None),
    (-88.565, 1.5, (1.48749, 70.4)),
    (35.7, 6.5, (1.92286, 20.9)),
    (0.0, 2.7, None),
    (-65.715, 1.5, (1.883, 40.8)),  # 15
    (0.0, 35.169, None),
    (0.0, 4.0, (1.7433, 49.2)),
    (-93.48, 0.1, None),
    (89.639, 8.0, (1.48749, 70.4)),
    (-62.002, 2.0, (1.80518, 25.5)),  # 20
    (-184.351, 10.678, None),
    (0.0, 1.0, None),  # 22: stop
    (43.529, 2.0, (1.84666, 23.8)),
    (26.385, 7.68, (1.7725, 49.6)),
    (48.636, 15.534, None),  # 25
    (67.884, 9.0, (1.84666, 23.8)),
    (-33.992, 1.5, (1.7495, 35)),
    (25.363, 5.0, (1.84666, 23.8)),
    (38.192, 4.283, None),
    (54.56, 10.0, (1.497, 81.6)),  # 30
    (-26.533, 3.0, (1.92286, 20.9)),
    (-66.25, 57.918, None),
    (0.0, 3.0, (1.51872, 64.2)),
    (0.0, 1.0, None),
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

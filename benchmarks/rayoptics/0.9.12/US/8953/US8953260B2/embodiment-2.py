"""US8953260B2/embodiment-2: camera lens, 7 elements, 44.9 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 44.9 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.51, 1.1, (1.8061, 33.3)),  # 1
    (15.296, 5.65, (1.6968, 55.5)),
    (62.949, 0.1, None),
    (28.553, 3.12, (1.713, 53.9)),
    (90.302, 2.89, None),  # 5
    (-198.933, 1.1, (1.618, 63.4)),
    (20.997, 7.41, None),
    (0.0, 11.49, None),  # 8: stop
    (33.261, 4.31, (1.83481, 42.7)),
    (-40.992, 0.1, None),  # 10
    (32.698, 2.95, (1.7725, 49.6)),
    (721.47, 1.25, None),
    (-39.275, 1.1, (1.76182, 26.6)),
    (23.53, 20.7, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 15
    (0.0, 0.69, None),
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

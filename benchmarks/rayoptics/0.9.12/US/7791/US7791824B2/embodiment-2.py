"""US7791824B2/embodiment-2: camera lens, 9 elements, 84.98 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 84.98 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.992, 10.01, (1.618, 63.4)),  # 1
    (-644.661, 0.1, None),
    (44.293, 7.612, (1.7725, 49.6)),
    (107.011, 2.811, None),
    (423.656, 4.402, (1.6727, 32.2)),  # 5
    (31.691, 2.365, None),
    (39.549, 7.879, (1.497, 81.6)),
    (-1892.483, 2.886, None),
    (-169.586, 3.816, (1.84666, 23.8)),
    (-54.935, 1.8, (1.60562, 43.7)),  # 10
    (29.224, 13.654, None),
    (0.0, 5.246, None),  # 12: stop
    (-32.92, 2.0, (1.68893, 31.2)),
    (88.868, 6.85, (1.8042, 46.5)),
    (-40.746, 0.1, None),  # 15
    (76.063, 4.128, (1.8042, 46.5)),
    (-172.864, 35.864, None),
    (0.0, 3.7, (1.5168, 64.2)),
    (0.0, 0.726, None),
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

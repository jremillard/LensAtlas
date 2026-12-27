"""US12326542B2/embodiment-2: camera lens, 10 elements, 84 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 84 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.369, 8.128, (1.94595, 17.98)),  # 1
    (267.229, 3.444, None),
    (42.082, 10.265, (1.59282, 68.62)),
    (-1009.05, 1.9, (1.94595, 17.98)),
    (31.157, 2.949, None),  # 5
    (35.525, 7.158, (1.83481, 42.72)),
    (202.347, 2.22311, None),
    (2411.287, 1.9, (1.70154, 41.15)),
    (30.502, 10.27521, None),
    (0.0, 5.0, None),  # 10: stop
    (113.666, 3.0, (1.62004, 36.3)),
    (16.741, 12.404, (1.60311, 60.69)),
    (-48.669, 3.012, None),
    (-32.362, 3.0, (1.70154, 41.15)),
    (44.585, 7.319, (2.00069, 25.46)),  # 15
    (-43.277, 13.664, None),
    (-34.024, 3.0, (1.94595, 17.98)),
    (-61.45, 13.0, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 20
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

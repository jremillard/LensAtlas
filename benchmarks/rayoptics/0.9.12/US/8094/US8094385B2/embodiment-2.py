"""US8094385B2/embodiment-2: camera lens, 10 elements, 51.54 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 51.54 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-92.3, 2.0, (1.69895, 30.05)),  # 1
    (53.615, 7.63, None),
    (70.647, 8.921, (1.83481, 42.72)),
    (-89.098, 10.905, None),
    (44.445, 5.043, (1.90366, 31.32)),  # 5
    (113.586, 0.2, None),
    (29.801, 4.099, (1.90366, 31.32)),
    (37.681, 2.064, None),
    (54.331, 1.9, (1.69895, 30.05)),
    (21.62, 7.444, None),  # 10
    (0.0, 6.369, None),  # 11: stop
    (-27.739, 1.8, (1.84666, 23.78)),
    (75.595, 8.706, (1.618, 63.4)),
    (-35.249, 0.2, None),
    (-176.945, 2.0, (1.84666, 23.78)),  # 15
    (66.57, 6.0, (1.90366, 31.32)),
    (-62.619, 0.2, None),
    (154.78, 4.404, (1.90366, 31.32)),
    (-145.378, 32.6, None),
    (0.0, 2.0, (1.5168, 64.2)),  # 20
    (0.0, 3.065887, None),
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

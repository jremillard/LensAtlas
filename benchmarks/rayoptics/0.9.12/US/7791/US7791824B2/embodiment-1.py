"""US7791824B2/embodiment-1: camera lens, 9 elements, 84.95 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 84.95 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (194.328, 5.142, (1.618, 63.4)),  # 1
    (-503.431, 0.1, None),
    (57.278, 8.976, (1.497, 81.6)),
    (590.419, 0.1, None),
    (39.122, 8.408, (1.72916, 54.7)),  # 5
    (108.077, 1.52, None),
    (166.262, 2.5, (1.68893, 31.2)),
    (30.27, 10.96, None),
    (-118.006, 3.05, (1.84666, 23.8)),
    (-61.142, 1.8, (1.54072, 47.2)),  # 10
    (39.859, 19.349, None),
    (0.0, 3.18, None),  # 12: stop
    (-98.407, 2.0, (1.69895, 30.1)),
    (50.395, 6.683, (1.8042, 46.5)),
    (-67.563, 0.2, None),  # 15
    (57.545, 3.726, (1.8042, 46.5)),
    (379.253, 35.864, None),
    (0.0, 3.7, (1.5168, 64.2)),
    (0.0, 0.733, None),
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

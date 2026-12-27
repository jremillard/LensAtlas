"""US7791824B2/embodiment-3: camera lens, 9 elements, 84.11 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 84.11 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.133, 9.17, (1.618, 63.4)),  # 1
    (-717.758, 0.1, None),
    (41.946, 9.89, (1.8042, 46.5)),
    (122.418, 1.27, None),
    (232.638, 2.5, (1.69895, 30.1)),  # 5
    (30.27, 2.06, None),
    (37.178, 7.91, (1.497, 81.6)),
    (231.052, 4.008, None),
    (-372.945, 4.36, (1.84666, 23.8)),
    (-53.2, 1.8, (1.744, 44.9)),  # 10
    (30.337, 13.552, None),
    (0.0, 4.51, None),  # 12: stop
    (-42.944, 2.57, (1.69895, 30.1)),
    (51.699, 7.74, (1.8042, 46.5)),
    (-43.14, 0.1, None),  # 15
    (56.745, 4.04, (1.8042, 46.5)),
    (1000.0, 36.97, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 0.528, None),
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

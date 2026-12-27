"""US8917456B2/example-6: camera lens, 9 elements, 58.19 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 58.19 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.4373, 3.5, (1.755, 52.3)),  # 1
    (617.7504, 0.1, None),
    (29.0, 4.0, (1.72916, 54.7)),
    (54.0884, 0.1, None),
    (17.6348, 3.55, (1.804, 46.6)),  # 5
    (35.0, 1.96, (1.8, 29.8)),
    (13.2126, 4.2, None),
    (0.0, 2.6, None),  # 8: stop
    (-1779.0479, 1.0, (1.80518, 25.4)),
    (18.0, 3.01, (1.497, 81.5)),  # 10
    (28.124, 2.62, None),
    (30.9963, 2.17, (1.80518, 25.4)),
    (-140.2612, 1.0, None),
    (-99.1042, 1.0, (1.804, 46.6)),
    (26.7466, 3.0, None),  # 15
    (36.8747, 4.8, (1.713, 53.9)),
    (-45.446, 22.1, None),
    (0.0, 2.85, (1.5168, 64.2)),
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

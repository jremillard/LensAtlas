"""US7643228B2/embodiment-3: telephoto lens, 16 elements, 294 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 294 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 3.3, (1.586, 58.6)),  # 1
    (0.0, 0.15, None),
    (118.585, 9.49, (1.7581, 51)),
    (-282.888, 0.39, (1.7088, 21.63)),
    (-245.58, 0.05, (1.5963, 13.86)),  # 5
    (-304.535, 0.15, None),
    (111.528, 6.25, (1.487, 70.4)),
    (790.662, 5.08, None),
    (-257.29, 3.4, (1.8571, 25.3)),
    (198.501, 0.15, None),  # 10
    (51.772, 7.14, (1.4872, 70.3)),
    (122.949, 8.63, None),
    (48.864, 3.0, (1.6224, 60.1)),
    (34.346, 10.96, None),
    (0.0, 0.0, None),  # 15: stop
    (0.0, 4.0, None),
    (165.105, 3.24, (1.7308, 26.9)),
    (-171.1, 2.0, (1.885, 41)),
    (81.708, 33.04, None),
    (103.672, 1.6, (1.85, 23)),  # 20
    (27.632, 6.69, (1.624, 36)),
    (-55.631, 0.75, None),
    (0.0, 0.0, None),
    (73.585, 4.11, (1.861, 26.8)),
    (-50.59, 1.5, (1.78, 50)),  # 25
    (25.3, 5.81, None),
    (-27.223, 1.5, (1.78, 50)),
    (-56.849, 2.74, None),
    (46.248, 7.0, (1.5348, 49.2)),
    (-30.195, 2.38, (1.885, 41)),  # 30
    (-70.012, 65.526118, None),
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

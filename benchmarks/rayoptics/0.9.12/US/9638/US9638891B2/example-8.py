"""US9638891B2/example-8: camera lens, 8 elements, 12.013 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 12.013 / 1.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (140.12024, 2.393, (1.51633, 64.14)),  # 1
    (-34.52595, 0.1, None),
    (9.57591, 2.13, (1.48749, 70.24)),
    (5.97897, 5.02, None),
    (-7.21336, 3.227, (1.52249, 59.83)),  # 5
    (17.11519, 0.958, None),
    (-136.87545, 2.174, (1.7725, 49.6)),
    (-12.8832, 1.5, None),
    (0.0, 1.766, None),  # 9: stop
    (52.27022, 3.287, (1.62041, 60.29)),  # 10
    (-9.15815, 3.8, (1.69895, 30.13)),
    (-13.59572, 0.1, None),
    (16.41569, 2.577, (1.80518, 25.42)),
    (8.51109, 4.5, (1.497, 81.54)),
    (-62.21834, 5.0, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 7.66, None),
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

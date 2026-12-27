"""US9042038B2/embodiment-3: telephoto lens, 17 elements, 392.115 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 392.115 / 4.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (700.0, 9.0, (1.48749, 70.44)),  # 1
    (-700.0, 0.15, None),
    (112.044, 19.5, (1.497, 81.61)),
    (-290.788, 1.3, None),
    (-303.799, 5.0, (1.7725, 49.62)),  # 5
    (109.954, 9.559, None),
    (100.26, 10.0, (1.497, 81.61)),
    (280.936, 0.1, None),
    (97.857, 10.0, (1.84666, 23.78)),
    (336.176, 27.661, None),  # 10
    (68.96, 10.48, (1.56883, 56.04)),
    (-405.456, 2.0, (1.84666, 23.78)),
    (49.495, 3.575, None),
    (83.128, 6.0, (1.883, 40.8)),
    (230.897, 4.508137, None),  # 15
    (333.795, 4.3, (1.84666, 23.78)),
    (-428.496, 1.21, (1.7495, 35.04)),
    (65.262, 17.785584, None),
    (150.986, 2.0, (1.84666, 23.78)),
    (39.812, 7.95, (1.58144, 40.89)),  # 20
    (-118.396, 2.116, None),
    (-274.443, 5.0, (1.84666, 23.78)),
    (-38.59, 1.0, (1.8061, 33.27)),
    (67.09, 3.104, None),
    (104.599, 4.0, (1.84666, 23.78)),  # 25
    (0.0, 35.0, None),
    (0.0, 15.328, None),  # 27: stop
    (-134.847, 6.44, (1.68893, 31.16)),
    (-50.122, 4.933, None),
    (-60.371, 1.5, (1.48749, 70.44)),  # 30
    (-700.0, 86.50031, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 1.015123, None),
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

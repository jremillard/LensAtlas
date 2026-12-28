"""US11042013B2/example-5: telephoto lens, 7 elements, 31.3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 303.0
STOP = 5
EPD = 31.3 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-500.0, 6.0, (1.8044, 39.59)),  # 1
    (-55.42, 11.58, None),
    (-21.67, 9.5, (1.51633, 64.14)),
    (7232.91, 0.8, None),
    (0.0, 1.62, None),  # 5: stop
    (-25.67, 2.87, (1.54814, 45.78)),
    (21.08, 2.25, None),
    (29.89, 7.78, (1.6516, 58.55)),
    (-22.33, 8.79, None),
    (28.32, 8.0, (1.64, 60.08)),  # 10
    (-32.4, 1.09, None),
    (-24.53, 9.5, (1.6727, 32.1)),
    (21.61, 4.22, None),
    (34.87, 7.11, (1.804, 46.58)),
    (-49.15, 1.39, None),  # 15
    (0.0, 20.0, (1.58913, 61.14)),
    (0.0, 6.0, None),
    (0.0, 1.1, (1.51823, 58.9)),
    (0.0, 3.95, None),
    (0.0, 0.041122, None),  # 20
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

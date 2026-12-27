"""US10353185B2/embodiment-1: telephoto lens, 15 elements, 392.18 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392.18 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (292.465, 15.81, (1.48749, 70.45)),  # 1
    (-517.524, 29.13, None),
    (145.749, 21.85, (1.43387, 95.1)),
    (-310.36, 0.08, None),
    (-309.759, 4.3, (1.65412, 39.68)),  # 5
    (260.211, 26.17, None),
    (90.793, 15.28, (1.43387, 95.1)),
    (529.656, 0.25, None),
    (67.742, 6.0, (1.48749, 70.23)),
    (52.993, 29.99, None),  # 10
    (807.025, 6.6, (1.8081, 22.76)),
    (-149.923, 3.2, (1.834, 37.16)),
    (132.03, 81.82, None),
    (0.0, 3.43, None),  # 14: stop
    (365.029, 6.38, (1.6516, 58.55)),  # 15
    (-64.603, 2.18, (1.84666, 23.78)),
    (-140.611, 4.43, None),
    (88.023, 4.87, (1.84666, 23.78)),
    (-141.829, 1.7, (1.6968, 55.53)),
    (40.372, 5.33, None),  # 20
    (-141.777, 1.7, (1.83481, 42.71)),
    (95.226, 3.39, None),
    (99.547, 5.56, (1.804, 46.57)),
    (-250.416, 10.03, None),
    (59.528, 7.72, (1.74951, 35.33)),  # 25
    (-105.426, 2.0, (1.8081, 22.76)),
    (107.015, 4.26, None),
    (0.0, 2.2, (1.51633, 64.14)),
    (0.0, 22.09, None),
    (0.0, 44.0, None),  # 30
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

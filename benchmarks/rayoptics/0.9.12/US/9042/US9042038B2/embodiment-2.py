"""US9042038B2/embodiment-2: telephoto lens, 13 elements, 391.997 mm, f/4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 391.997 / 4.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (448.071, 10.0, (1.48749, 70.44)),  # 1
    (-448.071, 0.1, None),
    (101.447, 19.3, (1.497, 81.61)),
    (-292.79, 0.143, None),
    (-320.628, 5.3, (1.7725, 49.62)),  # 5
    (541.76, 49.323, None),
    (92.091, 2.5, (1.6968, 55.46)),
    (45.748, 17.3, (1.497, 81.61)),
    (529.597, 4.502738, None),
    (443.518, 4.53, (1.84666, 23.78)),  # 10
    (-152.131, 1.5, (1.83481, 42.72)),
    (85.162, 39.626478, None),
    (0.0, 3.85, None),  # 13: stop
    (34.823, 8.0, (1.56883, 56.04)),
    (448.071, 2.0, (1.84666, 23.78)),  # 15
    (35.837, 4.24, None),
    (138.726, 5.3, (1.5168, 64.2)),
    (-138.726, 3.018, None),
    (-126.198, 3.81, (1.84666, 23.78)),
    (-32.485, 1.0, (1.7495, 35.04)),  # 20
    (59.13, 20.759, None),
    (87.561, 6.0, (1.84666, 23.78)),
    (-1000.0, 92.697846, None),
    (0.0, 4.0, (1.5168, 64.2)),
    (0.0, 0.99578, None),  # 25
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

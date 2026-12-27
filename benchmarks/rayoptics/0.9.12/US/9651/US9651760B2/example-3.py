"""US9651760B2/example-3: telephoto lens, 12 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.9995, 6.7523, (1.48749, 70.24)),  # 1
    (297.4701, 0.0555, None),
    (100.9196, 6.7584, (1.84666, 23.78)),
    (958.468, 0.3938, None),
    (52.412, 10.6602, (1.497, 81.54)),  # 5
    (-236.6176, 3.8971, (1.95375, 32.32)),
    (107.3771, 2.099, None),
    (88.4282, 3.2539, (1.80518, 25.42)),
    (35.2729, 7.1969, (1.53775, 74.7)),
    (525.8297, 1.12, None),  # 10
    (-937.0024, 3.488, (1.497, 81.54)),
    (39.005, 12.27, None),
    (0.0, 0.4407, None),  # 13: stop
    (46.9427, 3.9251, (1.7847, 26.29)),
    (23.2143, 6.6928, (1.53775, 74.7)),  # 15
    (-133.1981, 2.1155, None),
    (90.2737, 5.5514, (1.92286, 18.9)),
    (-31.7692, 8.1193, (1.76182, 26.52)),
    (19.9274, 8.3507, None),
    (23.1865, 8.3507, (1.68893, 31.07)),  # 20
    (39.8334, 12.6706, None),
    (0.0, 1.1134, (1.51633, 64.14)),
    (0.0, 3.2942, None),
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

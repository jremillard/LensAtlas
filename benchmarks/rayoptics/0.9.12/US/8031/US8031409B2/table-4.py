"""US8031409B2/table-4: telephoto lens, 14 elements, 85 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 85 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (94.5503, 4.0, (1.772499, 49.6)),  # 1
    (-102.5923, 0.1, None),
    (40.3226, 3.0, (1.603112, 60.64)),
    (161.8931, 1.2, None),
    (-198.2614, 1.3, (1.717362, 29.52)),  # 5
    (25.8028, 3.5, (1.743997, 44.78)),
    (260.612, 2.48182, None),
    (51.7013, 1.3, (1.5168, 64.12)),
    (20.5649, 3.3, None),
    (-38.0996, 1.3, (1.5168, 64.12)),  # 10
    (29.0031, 1.7, (1.84666, 23.78)),
    (55.4855, 17.57212, None),
    (0.0, 16.2106, None),  # 13: stop
    (396.7224, 2.5, (1.49782, 82.56)),
    (-69.1295, 0.1, None),  # 15
    (34.9897, 1.3, (1.84666, 23.78)),
    (19.904, 4.5, (1.607379, 56.81)),
    (-66.9784, 3.38562, None),
    (477.6668, 1.3, (1.834, 37.16)),
    (18.0165, 2.5, (1.84666, 23.78)),  # 20
    (30.7025, 7.52193, None),
    (-23.029, 1.5, (1.518229, 58.9)),
    (-42.6798, 0.1, None),
    (70.7338, 3.5, (1.785896, 44.2)),
    (-80.8632, 43.26878, None),  # 25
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

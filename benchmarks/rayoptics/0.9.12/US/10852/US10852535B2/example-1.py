"""US10852535B2/example-1: telephoto lens, 16 elements, 242.52 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 242.52 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (436.2065, 4.3542, (1.48749, 70.24)),  # 1
    (-436.2065, 0.2438, None),
    (90.3149, 9.1985, (1.497, 81.54)),
    (-303.039, 1.9496, (1.6516, 58.62)),
    (192.7307, 1.3619, None),  # 5
    (53.259, 2.0706, (1.51742, 52.43)),
    (35.0424, 10.6348, (1.497, 81.54)),
    (103.2588, 10.1387, None),
    (58.2805, 4.3382, (1.90366, 31.31)),
    (125.5233, 1.9418, (1.8061, 40.93)),  # 10
    (35.6304, 16.9295, None),
    (42.8907, 2.2673, (1.56732, 42.82)),
    (30.2253, 6.884, (1.43875, 94.66)),
    (438.6286, 8.2402, None),
    (0.0, 3.6368, None),  # 15: stop
    (357.1219, 1.0199, (1.8515, 40.78)),
    (50.003, 3.1226, None),
    (-78.3563, 0.958, (1.72916, 54.09)),
    (35.9157, 3.2645, (1.84666, 23.78)),
    (118.8928, 6.32, None),  # 20
    (122.1512, 2.6266, (1.89286, 20.36)),
    (50.0834, 8.2404, (1.651, 56.24)),
    (-108.8489, 19.9574, None),
    (135.4182, 5.0025, (1.62588, 35.7)),
    (-95.7474, 16.7689, None),  # 25
    (-108.9483, 1.493, (1.6993, 51.11)),
    (-787.3933, 62.97, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 5.8797, None),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))

"""US10739556B2/example-1: telephoto lens, 16 elements, 242.544 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 242.544 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (437.94809, 4.34, (1.48749, 70.24)),  # 1
    (-437.94809, 0.23, None),
    (88.23561, 9.23, (1.497, 81.54)),
    (-318.68, 1.95, (1.6516, 58.62)),
    (184.29057, 1.05, None),  # 5
    (52.2197, 2.06, (1.51742, 52.43)),
    (35.07, 10.6, (1.497, 81.54)),
    (99.36236, 10.11, None),
    (58.26089, 4.38, (1.90366, 31.31)),
    (128.22, 1.95, (1.8061, 40.93)),  # 10
    (34.81582, 16.62, None),
    (41.4281, 2.32, (1.56732, 42.82)),
    (29.503, 7.11, (1.43875, 94.66)),
    (439.02961, 8.52, None),
    (0.0, 3.71, None),  # 15: stop
    (356.6297, 1.03, (1.8515, 40.78)),
    (50.9986, 2.89, None),
    (-79.33003, 0.9, (1.72916, 54.09)),
    (34.971, 3.28, (1.84666, 23.78)),
    (109.9049, 6.41, None),  # 20
    (130.59, 2.63, (1.89286, 20.36)),
    (45.984, 7.61, (1.67003, 47.2)),
    (-108.53459, 20.15, None),
    (129.07707, 5.69, (1.60342, 38.03)),
    (-82.47672, 16.42, None),  # 25
    (-104.71763, 1.75, (1.72916, 54.68)),
    (-1000.23651, 68.817, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.026, None),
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

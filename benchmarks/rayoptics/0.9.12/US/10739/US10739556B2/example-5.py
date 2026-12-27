"""US10739556B2/example-5: telephoto lens, 16 elements, 242.543 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 242.543 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (438.63112, 4.341, (1.48749, 70.24)),  # 1
    (-438.63112, 0.247, None),
    (92.49952, 9.151, (1.497, 81.54)),
    (-281.77308, 1.944, (1.6516, 58.62)),
    (199.52458, 2.02, None),  # 5
    (51.99674, 2.104, (1.51742, 52.43)),
    (35.05062, 10.529, (1.497, 81.54)),
    (100.42818, 9.278, None),
    (58.2823, 4.403, (1.90366, 31.31)),
    (128.78569, 2.008, (1.8061, 40.93)),  # 10
    (35.51925, 16.124, None),
    (40.13445, 2.005, (1.60562, 43.71)),
    (28.70635, 7.324, (1.43387, 95.18)),
    (438.63092, 8.543, None),
    (0.0, 3.724, None),  # 15: stop
    (357.14738, 1.02, (1.8515, 40.78)),
    (50.57626, 3.094, None),
    (-79.4234, 0.977, (1.72916, 54.09)),
    (35.36718, 3.249, (1.84666, 23.78)),
    (110.50728, 6.394, None),  # 20
    (152.50777, 2.635, (1.89286, 20.36)),
    (48.23139, 7.735, (1.67003, 47.2)),
    (-107.6679, 19.429, None),
    (117.69688, 6.666, (1.60342, 38.03)),
    (-85.7764, 16.518, None),  # 25
    (-108.12557, 1.484, (1.72916, 54.68)),
    (-1000.01947, 68.82, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.032, None),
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

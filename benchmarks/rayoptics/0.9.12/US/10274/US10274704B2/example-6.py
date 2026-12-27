"""US10274704B2/example-6: camera lens, 13 elements, 108.45 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 108.45 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.6984, 4.4102, (1.883, 40.76)),  # 1
    (732.2274, 0.0916, None),
    (74.5741, 3.23, (1.5168, 64.2)),
    (54.8374, 5.5204, (1.72366, 55.32)),
    (154.0016, 2.6253, None),  # 5
    (9667.1715, 2.1762, (1.62992, 35.01)),
    (36.7805, 9.6345, (1.53775, 74.7)),
    (-617.5831, 8.1424, None),
    (0.0, 4.8056, None),  # 9: stop
    (-302.0827, 3.1284, (1.95906, 17.47)),  # 10
    (-64.3972, 1.298, (1.8515, 40.78)),
    (51.2655, 19.5936, None),
    (-165.734, 4.426, (1.53775, 74.7)),
    (-39.071, 1.5407, (1.68893, 31.07)),
    (-61.1346, 0.0457, None),  # 15
    (57.8453, 9.6696, (1.59522, 67.73)),
    (-35.6863, 1.7485, (1.72825, 28.46)),
    (109.5262, 12.77, None),
    (166.2597, 6.8084, (2.001, 29.13)),
    (-70.0666, 14.0757, None),  # 20
    (-45.1738, 1.6096, (1.5168, 64.2)),
    (148.8755, 25.3489, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.011, None),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))

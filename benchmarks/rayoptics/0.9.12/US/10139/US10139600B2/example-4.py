"""US10139600B2/example-4: camera lens, 14 elements, 108.71 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 108.71 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (107.308, 4.1739, (1.95375, 32.32)),  # 1
    (456.5514, 0.0916, None),
    (91.2967, 6.8951, (1.53775, 74.7)),
    (-213.6548, 1.7216, (1.56732, 42.82)),
    (47.0462, 5.3074, (1.883, 40.76)),  # 5
    (109.264, 1.7362, None),
    (211.7188, 1.7016, (1.6398, 34.47)),
    (31.7422, 9.0693, (1.53775, 74.7)),
    (537.2566, 7.3712, None),
    (0.0, 4.8321, None),  # 10: stop
    (-461.3564, 2.8696, (1.95906, 17.47)),
    (-82.1465, 1.298, (1.8515, 40.78)),
    (54.5189, 20.4938, None),
    (-356.0335, 4.4264, (1.53775, 74.7)),
    (-43.5657, 1.541, (1.68893, 31.07)),  # 15
    (-121.0697, 0.0457, None),
    (47.6863, 12.8904, (1.59522, 67.73)),
    (-76.6387, 1.9783, (1.72825, 28.46)),
    (69.6963, 6.6427, None),
    (101.0643, 6.808, (2.001, 29.13)),  # 20
    (-103.6279, 18.9064, None),
    (-37.0799, 1.6096, (1.5168, 64.2)),
    (-152.7629, 22.3, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.016, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))

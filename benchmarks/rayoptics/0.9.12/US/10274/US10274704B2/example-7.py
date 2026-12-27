"""US10274704B2/example-7: camera lens, 13 elements, 114.5 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 114.5 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (104.6453, 6.0955, (1.94, 28.45)),  # 1
    (650.9586, 0.4826, None),
    (62.2091, 7.7235, (1.497, 81.61)),
    (161.7608, 2.4154, None),
    (1867.0558, 1.9316, (1.69654, 30.25)),  # 5
    (47.5915, 4.3474, None),
    (75.9174, 3.8636, (1.497, 81.61)),
    (160.1419, 12.0754, None),
    (95.0491, 1.6043, (1.57116, 41.66)),
    (31.1001, 12.569, (1.618, 63.33)),  # 10
    (-240.9588, 5.3126, None),
    (0.0, 6.762, None),  # 12: stop
    (-116.0939, 3.139, (1.95906, 17.47)),
    (-54.272, 1.4586, (1.70197, 35.65)),
    (48.4916, 6.2791, None),  # 15
    (-118.0709, 3.8644, (1.497, 81.61)),
    (-62.1677, 19.908, None),
    (83.789, 8.694, (1.79065, 48.94)),
    (-50.9544, 3.8744, (1.72177, 28.91)),
    (-161.0091, 0.0479, None),  # 20
    (-199.5179, 7.2454, (1.90486, 37.51)),
    (-81.9311, 7.8732, None),
    (-58.8558, 1.9799, (1.55999, 43.75)),
    (133.3033, 28.8163, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.0189, None),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))

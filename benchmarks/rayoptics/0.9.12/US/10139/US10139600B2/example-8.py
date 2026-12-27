"""US10139600B2/example-8: camera lens, 14 elements, 112.79 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 112.79 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (103.843, 3.7404, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (86.0594, 5.9804, (1.59282, 68.62)),
    (-802.598, 0.4828, None),
    (0.0, 1.8504, (1.51742, 52.43)),  # 5
    (67.2071, 4.5996, (1.883, 39.22)),
    (189.9282, 1.5273, None),
    (0.0, 1.7714, (1.6398, 34.49)),
    (32.7704, 10.0753, (1.55032, 75.5)),
    (0.0, 8.1423, None),  # 10
    (0.0, 4.9558, None),  # 11: stop
    (-304.0663, 2.6215, (2.1042, 17.02)),
    (-88.3528, 1.2286, (1.883, 39.22)),
    (51.3848, 17.9121, None),
    (-270.58, 4.4432, (1.55032, 75.5)),  # 15
    (-47.6213, 1.6334, (1.68893, 31.16)),
    (-103.0283, 0.1, None),
    (51.446, 8.7496, (1.59282, 68.62)),
    (-76.6667, 1.8404, (1.76182, 26.61)),
    (76.6667, 12.3269, None),  # 20
    (121.5127, 6.9511, (2.001, 29.13)),
    (-94.5159, 20.4244, None),
    (-42.7014, 1.5636, (1.5168, 64.2)),
    (-236.9069, 21.9965, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.014, None),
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

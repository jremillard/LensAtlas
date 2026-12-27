"""US10274704B2/example-8: camera lens, 13 elements, 96.69 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 96.69 / 2.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (92.0791, 3.6536, (1.755, 52.32)),  # 1
    (582.1007, 0.009, None),
    (84.2893, 1.7494, (1.5168, 64.2)),
    (44.6695, 5.2204, (1.883, 40.76)),
    (121.3438, 1.9515, None),  # 5
    (351.0534, 1.7839, (1.6398, 34.47)),
    (28.4561, 9.7577, (1.53775, 74.7)),
    (7722.3452, 4.5671, None),
    (0.0, 3.9146, None),  # 9: stop
    (-332.6098, 2.7206, (1.95906, 17.47)),  # 10
    (-65.0147, 1.1831, (1.8515, 40.78)),
    (48.9277, 18.0916, None),
    (-106.6363, 4.1847, (1.53775, 74.7)),
    (-31.3357, 1.4351, (1.68893, 31.07)),
    (-63.8641, 0.0433, None),  # 15
    (50.0226, 12.1894, (1.59522, 67.73)),
    (-39.328, 1.8709, (1.72151, 29.23)),
    (94.1394, 7.1162, None),
    (142.3173, 6.5254, (2.001, 29.13)),
    (-72.9233, 17.8346, None),  # 20
    (-35.7443, 1.5526, (1.48749, 70.24)),
    (-499.7198, 23.9112, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0152, None),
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

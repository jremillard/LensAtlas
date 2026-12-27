"""US10274709B2/example-3: camera lens, 14 elements, 116.312 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 116.312 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (77.12073, 4.852, (1.48749, 70.24)),  # 1
    (-423.87755, 0.15, None),
    (46.47039, 6.246, (1.497, 81.54)),
    (-182.16226, 1.3, (1.72047, 34.71)),
    (36.76489, 0.76, None),  # 5
    (46.4585, 3.996, (1.83481, 42.72)),
    (525.46653, 3.049, None),
    (-303.01778, 1.3, (1.83481, 42.72)),
    (35.34355, 5.236, None),
    (-89.44772, 1.31, (1.56732, 42.82)),  # 10
    (35.92053, 5.5, (1.85478, 24.8)),
    (-350.37437, 21.356, None),
    (0.0, 2.0, None),  # 13: stop
    (104.33762, 6.227, (1.59522, 67.73)),
    (-36.53939, 1.3, (1.834, 37.16)),  # 15
    (-78.35512, 24.639, None),
    (-98.53784, 2.681, (1.8, 29.84)),
    (-48.81399, 1.061, None),
    (165.53791, 6.179, (1.497, 81.54)),
    (-39.83303, 1.3, (1.74, 28.3)),  # 20
    (-142.11339, 25.029, None),
    (-50.34783, 1.31, (1.79952, 42.22)),
    (42.38871, 6.25, (1.85026, 32.27)),
    (7916.50148, 36.726, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.031, None),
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

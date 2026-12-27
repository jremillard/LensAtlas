"""US12791833B2/example-15: camera lens, 11 elements, 8.23 mm, f/5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.3026, 1.0001, (1.80809, 22.76)),  # 1
    (5.9103, 1.6293, None),
    (26.429, 0.9998, (1.79952, 42.24)),
    (9.4461, 1.4202, None),
    (0.0, 1.0098, (1.618, 63.32)),  # 5
    (6.9299, 3.6557, (1.834, 37.17)),
    (-13.6738, 0.0998, None),
    (7.2597, 1.4739, (1.52841, 76.45)),
    (3.3522, 0.9424, None),
    (5.8766, 1.7905, (1.834, 37.17)),  # 10
    (7.7497, 1.1185, None),
    (0.0, 0.4998, None),  # 12: stop
    (0.0, 2.6295, (1.6993, 51.11)),
    (-5.8734, 0.0998, None),
    (33.6713, 0.9998, (1.80809, 22.76)),  # 15
    (7.9332, 2.4041, None),
    (16.1563, 4.2077, (1.497, 81.54)),
    (-6.7304, 0.7498, (1.85478, 24.8)),
    (-12.015, 1.9916, None),
    (0.0, 2.355, (1.6727, 32.1)),  # 20
    (-23.6162, 4.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.3589, None),  # 25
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))

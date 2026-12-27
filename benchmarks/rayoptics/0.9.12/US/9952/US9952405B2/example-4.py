"""US9952405B2/example-4: camera lens, 10 elements, 64.88 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 64.88 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.9528, 4.4286, (1.83481, 42.72)),  # 1
    (67.2241, 0.2, None),
    (23.6128, 4.5011, (1.51633, 64.14)),
    (127.1184, 0.01, None),
    (112.8541, 1.014, (1.6398, 34.47)),  # 5
    (16.057, 8.8196, None),
    (0.0, 8.837, None),  # 7: stop
    (-18.8301, 2.94, (1.59282, 68.62)),
    (-13.3804, 1.2701, (1.5927, 35.31)),
    (-66.6656, 0.3191, None),  # 10
    (-52.5261, 3.7804, (2.001, 29.13)),
    (-33.7983, 0.4204, None),
    (-320.6735, 4.2, (1.7432, 49.34)),
    (-39.2668, 1.26, None),
    (-2705.5138, 3.3597, (1.62334, 65.17)),  # 15
    (-93.3343, 4.2004, None),
    (-74.0, 2.3096, (1.67702, 31.64)),
    (288.4012, 0.8396, None),
    (3614.1596, 3.3604, (1.883, 40.8)),
    (-131.8879, 30.0, None),  # 20
    (0.0, 3.0, (1.5168, 64.2)),
    (0.0, 1.9578, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

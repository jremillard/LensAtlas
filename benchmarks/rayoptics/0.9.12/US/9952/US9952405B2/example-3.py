"""US9952405B2/example-3: camera lens, 10 elements, 65.74 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 65.74 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.9959, 4.58, (1.83481, 42.72)),  # 1
    (67.981, 0.2, None),
    (24.4138, 4.31, (1.51633, 64.14)),
    (149.7073, 0.039, None),
    (140.7795, 0.84, (1.6398, 34.47)),  # 5
    (15.8829, 10.1617, None),
    (0.0, 7.5, None),  # 7: stop
    (-18.1394, 2.94, (1.59282, 68.62)),
    (-13.1502, 1.27, (1.5927, 35.31)),
    (-66.667, 0.27, None),  # 10
    (-54.1978, 3.76, (2.001, 29.13)),
    (-35.0404, 0.42, None),
    (-180.8773, 4.0, (1.7432, 49.34)),
    (-38.7183, 1.26, None),
    (0.0, 3.78, (1.72916, 54.68)),  # 15
    (-105.3546, 2.53, (1.68893, 31.07)),
    (209.9896, 5.41, None),
    (224.9639, 3.78, (1.883, 40.8)),
    (-224.9639, 30.0, None),
    (0.0, 3.0, (1.5168, 64.2)),  # 20
    (0.0, 1.9285, None),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))

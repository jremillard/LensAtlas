"""US9952405B2/example-1: camera lens, 10 elements, 62.12 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 62.12 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.3262, 4.23, (1.95375, 32.32)),  # 1
    (66.8687, 0.13, None),
    (21.5069, 5.21, (1.48749, 70.24)),
    (111.0969, 0.05, None),
    (92.4044, 1.6, (1.69895, 30.13)),  # 5
    (15.4525, 7.908, None),
    (0.0, 10.211, None),  # 7: stop
    (-18.1789, 2.36, (1.59282, 68.62)),
    (-15.633, 1.05, (1.5927, 35.31)),
    (-39.9853, 0.68, None),  # 10
    (-59.5014, 2.96, (1.788, 47.37)),
    (-32.4883, 0.1, None),
    (-93.3949, 3.65, (1.816, 46.62)),
    (-32.4022, 1.26, None),
    (200.7689, 6.93, (1.6968, 55.53)),  # 15
    (-42.01, 1.47, (1.60342, 38.03)),
    (0.0, 4.87, None),
    (-85.0921, 1.44, (1.51633, 64.14)),
    (-328.1791, 30.0, None),
    (0.0, 3.25, (1.5168, 64.2)),  # 20
    (0.0, 0.8182, None),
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

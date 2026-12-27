"""US10620409B2/data-2: camera lens, 12 elements, 18.53 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 18.53 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.86, 10.0, (1.741, 52.64)),  # 1
    (-51.07, 1.0, (1.6485, 53.02)),
    (13.249, 3.26, None),
    (-117.854, 1.0, (1.6485, 53.02)),
    (16.15, 1.92, None),  # 5
    (139.885, 5.0, (1.79952, 42.23)),
    (-26.679, 2.64, None),
    (-14.086, 7.0, (1.757, 47.82)),
    (-17.407, 6.0, None),
    (0.0, 0.97, None),  # 10: stop
    (42.208, 3.0, (1.51633, 64.14)),
    (22.786, 7.96, None),
    (49.524, 10.0, (1.497, 81.55)),
    (-23.795, 0.15, None),
    (93.809, 1.0, (1.6134, 44.27)),  # 15
    (22.796, 10.0, (1.497, 81.55)),
    (-19.427, 1.0, (1.6134, 44.27)),
    (-58.668, 0.15, None),
    (30.859, 1.0, (1.64, 60.08)),
    (16.853, 9.45, (1.497, 81.55)),  # 20
    (-330.628, 0.5, None),
    (0.0, 24.0, (1.51633, 64.14)),
    (0.0, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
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

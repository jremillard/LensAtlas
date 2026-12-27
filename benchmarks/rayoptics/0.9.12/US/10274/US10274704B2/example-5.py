"""US10274704B2/example-5: camera lens, 13 elements, 112.52 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 112.52 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (142.9591, 3.7479, (1.902, 25.26)),  # 1
    (760.5207, 0.0964, None),
    (61.8323, 8.6559, (1.59522, 67.73)),
    (-361.3655, 1.9419, (1.66998, 39.27)),
    (63.4768, 4.2987, (1.883, 40.76)),  # 5
    (150.7495, 1.1994, None),
    (245.7159, 1.7872, (1.6668, 33.05)),
    (35.2319, 9.0394, (1.53775, 74.7)),
    (579.1724, 8.6944, None),
    (0.0, 4.3466, None),  # 10: stop
    (-248.4832, 3.0912, (1.95906, 17.47)),
    (-68.2, 1.314, (1.79952, 42.22)),
    (50.5647, 19.9748, None),
    (636.5031, 3.8644, (1.53775, 74.7)),
    (-77.7425, 0.048, None),  # 15
    (68.9992, 9.0855, (1.618, 63.33)),
    (-41.8764, 2.415, (1.78472, 25.68)),
    (102.7659, 12.4147, None),
    (145.6695, 7.4869, (2.001, 29.13)),
    (-70.9468, 9.6024, None),  # 20
    (-54.342, 1.4004, (1.51633, 64.06)),
    (82.3881, 28.0562, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0158, None),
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

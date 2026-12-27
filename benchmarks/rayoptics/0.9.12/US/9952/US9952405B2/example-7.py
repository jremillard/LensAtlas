"""US9952405B2/example-7: camera lens, 9 elements, 65.35 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 65.35 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.9198, 3.55, (1.883, 40.76)),  # 1
    (72.972, 0.2087, None),
    (25.0232, 5.44, (1.48749, 70.24)),
    (359.6764, 0.039, None),
    (258.2155, 1.88, (1.60342, 38.03)),  # 5
    (16.5719, 9.62, None),
    (0.0, 7.83, None),  # 7: stop
    (-20.2655, 2.52, (1.72825, 28.46)),
    (-108.0074, 5.44, (1.7859, 44.2)),
    (-33.1607, 0.118, None),  # 10
    (-576.0779, 5.44, (1.7432, 49.34)),
    (-38.002, 2.0, None),
    (1014.2223, 5.02, (1.6968, 55.53)),
    (-52.2767, 3.78, (1.60342, 38.03)),
    (-95.711, 5.44, None),  # 15
    (-56.8129, 2.51, (1.51633, 64.14)),
    (-448.9119, 28.0, None),
    (0.0, 3.0, (1.5168, 64.2)),
    (0.0, 1.9398, None),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

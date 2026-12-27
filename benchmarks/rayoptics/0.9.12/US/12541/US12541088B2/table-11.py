"""US12541088B2/table-11: camera lens, 7 elements, 1 mm, f/5.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1 / 5.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2096, (1.768, 71.7)),  # 1
    (0.0, 0.1677, None),
    (3.3566, 0.2348, (1.90043, 37.37)),
    (0.8846, 0.2348, None),
    (0.0, 0.4, (2.001, 29.13)),  # 5
    (0.0, 0.0139, None),
    (0.0, 0.5041, (2.001, 29.13)),
    (0.0, 0.6886, (2.001, 29.13)),
    (0.0, 0.5031, (2.001, 29.13)),
    (0.0, 0.0293, None),  # 10: stop
    (0.0, 0.4863, (2.1042, 17.02)),
    (-3.3566, 0.4807, None),
    (2.2523, 0.7044, (1.6968, 55.53)),
    (-2.8912, 0.2935, (1.92286, 20.88)),
    (1.8691, 0.1174, None),  # 15
    (4.0425, 0.6457, (1.95375, 32.32)),
    (-2.1684, 0.0839, None),
    (0.0, 0.26, (1.69895, 30.13)),
    (1.5244, 0.8385, (1.804, 46.53)),
    (-14.5231, 0.4074, None),  # 20
    (0.0, 1.5932, (2.001, 29.13)),
    (0.0, -0.02584, None),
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

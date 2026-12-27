"""US6994668B2/embodiment-4: camera lens, 6 elements, 1.742 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.742 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.576, (1.88299, 44.4)),  # 1
    (0.998, 0.353, None),
    (4.671, 0.431, (1.80609, 40.9)),
    (1.353, 1.083, (1.80518, 25.4)),
    (2035810.0, 0.0, None),  # 5
    (0.0, 0.05, None),  # 6: stop
    (-1964729.0, 1.088, (1.713, 53.9)),
    (-1.763, 0.1, None),
    (360.974, 1.2, (1.713, 53.9)),
    (-1.25, 0.5, (1.84665, 23.8)),  # 10
    (-3.407, 0.739, None),
    (0.0, 0.81, (1.5168, 64.2)),
    (0.0, 0.035, None),
    (0.0, 3.7, (1.55919, 53.9)),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, -0.199102, None),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

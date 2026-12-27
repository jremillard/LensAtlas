"""US9952406B2/table-1: camera lens, 7 elements, 4.547 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.547 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.95, 0.37, (1.544, 56.1)),  # 1: stop
    (2.711, 0.08, None),
    (2.478, 0.514, (1.544, 56.1)),
    (-7.494, 0.1, None),
    (-8.354, 0.24, (1.639, 23.2)),  # 5
    (4.731, 0.213, None),
    (4.292, 0.317, (1.639, 23.2)),
    (4.034, 0.121, None),
    (-35.733, 0.467, (1.544, 56.1)),
    (-3.222, 0.259, None),  # 10
    (-2.446, 0.352, (1.639, 23.2)),
    (-2.118, 0.401, None),
    (-9.809, 0.763, (1.534, 55.7)),
    (2.087, 0.154, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.6069, None),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
print(json.dumps(out))

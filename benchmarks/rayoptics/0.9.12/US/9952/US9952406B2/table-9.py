"""US9952406B2/table-9: camera lens, 7 elements, 4.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.4 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.931, 0.367, (1.544, 56.1)),  # 1: stop
    (2.993, 0.103, None),
    (2.75, 0.411, (1.544, 56.1)),
    (-11.262, 0.1, None),
    (-13.547, 0.24, (1.639, 23.2)),  # 5
    (4.743, 0.219, None),
    (3.212, 0.285, (1.544, 56.1)),
    (4.233, 0.33, None),
    (-6.818, 0.371, (1.544, 56.1)),
    (-2.855, 0.138, None),  # 10
    (-2.675, 0.428, (1.639, 23.2)),
    (-2.329, 0.323, None),
    (14.684, 0.674, (1.534, 55.7)),
    (1.55, 0.213, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.61, None),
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

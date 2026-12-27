"""US7324293B2/table-2: camera lens, 8 elements, 20.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.251, 2.76, (1.5864, 48.4)),  # 1: stop
    (97.504, 0.1, None),
    (15.993, 1.2, (1.77, 49)),
    (7.599, 3.54, None),
    (37.038, 1.2, (1.804, 46.6)),  # 5
    (9.052, 3.04, None),
    (15.781, 4.25, (1.75692, 26.8)),
    (-64.512, 3.58, None),
    (172.756, 2.51, (1.54001, 46.4)),
    (-11.089, 1.0, (1.807, 28)),  # 10
    (34.342, 0.87, None),
    (-105.548, 2.82, (1.48749, 70.2)),
    (-10.386, 0.1, None),
    (-167.462, 2.21, (1.65, 57.2)),
    (-18.013, 37.80677, None),  # 15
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

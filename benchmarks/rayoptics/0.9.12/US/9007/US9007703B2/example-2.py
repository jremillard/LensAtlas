"""US9007703B2/example-2: camera lens, 9 elements, 40 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 40 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.4867, 3.4, (1.805181, 25.42)),  # 1
    (52.7011, 0.3, None),
    (29.4779, 1.9, (1.743997, 44.79)),
    (13.3614, 12.5, None),
    (36.4689, 6.1, (1.772499, 49.6)),  # 5
    (-17.2077, 1.5, (1.548141, 45.78)),
    (118.9407, 2.404, None),
    (0.0, 7.2, None),  # 8: stop
    (-25.3642, 1.4, (1.740769, 27.79)),
    (44.3873, 1.7, None),  # 10
    (-58.1179, 3.3, (1.651597, 58.55)),
    (-23.8313, 0.2, None),
    (56.5111, 3.9, (1.740999, 52.64)),
    (-33.0293, 1.1, None),
    (-707.164, 1.6, (1.772499, 49.6)),  # 15
    (38.5522, 0.8, None),
    (58.7991, 3.0, (1.548141, 45.78)),
    (-64.8622, 39.8, None),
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

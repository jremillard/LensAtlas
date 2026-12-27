"""US12791839B2/example-2: camera lens, 5 elements, 23.29 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 23.29 / 8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.834, 1.02, (1.51742, 52.4)),  # 1
    (-25.826, 0.06, None),
    (0.0, 0.47, None),  # 3: stop
    (-7.218, 0.4, (1.7888, 28.4)),
    (47.558, 0.3, None),  # 5
    (-30.165, 1.15, (1.90043, 37.4)),
    (-9.008, 1.62, None),
    (-25.232, 1.77, (1.8707, 40.7)),
    (-9.587, 6.38, None),
    (-8.488, 0.85, (1.8515, 40.8)),  # 10
    (-20.683, 12.0, None),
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

"""US12831104B2/example-5: camera lens, 14 elements, 68.369 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 68.369 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (113.3605, 3.581, (1.9229, 18.9)),  # 1
    (259.4789, 2.0, None),
    (64.8154, 7.756, (1.7495, 35.28)),
    (-305.8877, 1.0, (1.9229, 18.9)),
    (89.4171, 9.65, None),  # 5
    (42.6939, 1.0, (1.9037, 31.34)),
    (24.8498, 8.072, (1.6584, 50.88)),
    (195.3643, 2.647, None),
    (0.0, 2.021, None),  # 9: stop
    (-123.7398, 2.263, (1.859, 22.73)),  # 10
    (-60.4222, 1.0, (1.5225, 59.84)),
    (34.0422, 20.093, None),
    (35.0724, 8.638, (1.6584, 50.88)),
    (-72.0999, 0.816, None),
    (-53.1994, 6.085, (2.0033, 28.27)),  # 15
    (-57.0661, 1.418, None),
    (200.0, 4.047, (1.5503, 75.5)),
    (-70.0, 1.0, (1.7888, 28.43)),
    (88.7178, 5.496, None),
    (146.9186, 1.0, (1.7847, 26.29)),  # 20
    (35.2338, 8.408, (2.001, 29.14)),
    (-294.1634, 5.492, None),
    (-25.418, 1.0, (1.6889, 31.07)),
    (-199.9991, 9.0, None),
    (0.0, 1.6, (1.5168, 63.88)),  # 25
    (0.0, 1.009549, None),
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

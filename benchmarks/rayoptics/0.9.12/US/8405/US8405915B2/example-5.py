"""US8405915B2/example-5: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (179.4338, 2.5, (1.8061, 40.9)),  # 1
    (89.5051, 10.0, (1.49782, 82.5)),
    (-446.64, 0.1, None),
    (110.9379, 5.5, (1.49782, 82.5)),
    (234.3333, 14.531, None),  # 5
    (92.309, 3.3, (1.78472, 25.7)),
    (70.7791, 8.4, (1.48749, 70.5)),
    (-25475.849, 2.0014, None),
    (1009.0937, 4.8, (1.80518, 25.4)),
    (-89.8865, 1.8, (1.7725, 49.6)),  # 10
    (65.0749, 4.0, None),
    (-181.3777, 1.7, (1.7725, 49.6)),
    (36.8152, 6.0, (1.78472, 25.7)),
    (226.5434, 4.2, None),
    (-66.7353, 2.0, (1.62299, 58.2)),  # 15
    (368.8553, 54.2333, None),
    (66.6763, 5.0, (1.56384, 60.7)),
    (-110.2881, 0.1, None),
    (44.79, 6.2, (1.48749, 70.5)),
    (-80.0154, 2.0, (1.7552, 27.5)),  # 20
    (132.4317, 0.1, None),
    (115.9136, 5.0, (1.48749, 70.5)),
    (-100.6044, 2.8656, None),
    (-47.5857, 4.0, (1.80809, 22.8)),
    (-36.6835, 1.8, (1.72916, 54.7)),  # 25
    (173.4251, 2.3, None),
    (0.0, 10.0853, None),  # 27: stop
    (470.5912, 4.0, (1.48749, 70.5)),
    (-41.7072, 0.1, None),
    (51.3411, 1.2, (1.801, 35)),  # 30
    (34.1887, 5.0, (1.48749, 70.5)),
    (-432.2669, 20.4765, None),
    (-31.9511, 1.1, (1.788, 47.4)),
    (32.823, 4.5, (1.6727, 32.1)),
    (-81.3002, 55.724328, None),  # 35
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

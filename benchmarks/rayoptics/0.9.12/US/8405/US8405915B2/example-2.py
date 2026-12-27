"""US8405915B2/example-2: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (176.1767, 3.1, (1.79952, 42.3)),  # 1
    (83.701, 8.5, (1.49782, 82.6)),
    (-8152.7306, 0.1, None),
    (90.6185, 7.8, (1.49782, 82.6)),
    (28397.549, 15.0817, None),  # 5
    (92.6435, 2.8, (1.84666, 23.8)),
    (69.3835, 9.5, (1.58913, 61.2)),
    (274.24, 2.0, None),
    (185.3195, 1.9, (1.816, 46.6)),
    (40.1404, 4.6, None),  # 10
    (-102.8423, 1.9, (1.755, 52.3)),
    (40.3224, 6.1, (1.80809, 22.8)),
    (-266.3547, 2.3, None),
    (-61.0923, 1.9, (1.816, 46.6)),
    (554.0525, 50.1722, None),  # 15
    (585.3312, 4.2, (1.6968, 55.5)),
    (-80.8093, 0.2, None),
    (55.237, 7.4, (1.603, 65.5)),
    (-84.0213, 2.3, (1.84666, 23.8)),
    (-1893.0691, 0.1, None),  # 20
    (60.6406, 2.9, (1.58913, 61.2)),
    (147.6093, 2.0, None),
    (81.2576, 2.5, (1.7552, 27.5)),
    (46.0346, 3.3, None),
    (-103.3563, 2.3, (1.744, 44.8)),  # 25
    (42.0032, 2.9, (1.84666, 23.8)),
    (245.2611, 4.1, None),
    (0.0, 22.6871, None),  # 28: stop
    (37.4902, 3.4, (1.48749, 70.5)),
    (128.4907, 12.2, None),  # 30
    (62.3471, 1.6, (1.7552, 27.5)),
    (23.3504, 5.8, (1.48749, 70.5)),
    (-62.7817, 10.9546, None),
    (-32.6512, 1.4, (1.795, 45.3)),
    (35.0907, 5.0, (1.7552, 27.5)),  # 35
    (-70.7458, 55.07608, None),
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

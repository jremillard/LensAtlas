"""US8405915B2/example-6: camera lens, 20 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (151.4355, 2.5, (1.804, 46.6)),  # 1
    (80.9045, 10.0, (1.49782, 82.5)),
    (-660.7905, 0.1, None),
    (103.7009, 5.5, (1.49782, 82.5)),
    (177.6269, 13.412, None),  # 5
    (97.7191, 3.3, (1.84666, 23.8)),
    (70.3201, 8.4, (1.58913, 61.2)),
    (2650.6755, 2.0, None),
    (2332.5539, 4.8, (1.80809, 22.8)),
    (-95.5599, 1.8, (1.8044, 39.6)),  # 10
    (66.949, 4.0, None),
    (-266.6149, 1.7, (1.7725, 49.6)),
    (29.9961, 7.0, (1.78472, 25.7)),
    (356.009, 4.2, None),
    (-70.4727, 2.0, (1.744, 44.8)),  # 15
    (286.5097, 52.6489, None),
    (47.3805, 7.9, (1.5168, 64.1)),
    (-59.1743, 0.2, None),
    (56.3209, 7.7, (1.48749, 70.5)),
    (-40.0873, 2.0, (1.80518, 25.4)),  # 20
    (-168.1697, 2.0, None),
    (0.0, 3.0, None),  # 22: stop
    (-46.934, 4.0, (1.84666, 23.8)),
    (-29.2304, 1.8, (1.741, 52.7)),
    (200.3114, 20.101, None),  # 25
    (490.9425, 4.0, (1.48749, 70.5)),
    (-67.955, 0.1, None),
    (60.1092, 1.2, (1.84666, 23.8)),
    (36.2041, 6.0, (1.48749, 70.5)),
    (-53.9995, 14.5969, None),  # 30
    (-31.7589, 1.1, (1.755, 52.3)),
    (46.0734, 3.7, (1.84666, 23.8)),
    (-8940.2754, 55.000017, None),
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

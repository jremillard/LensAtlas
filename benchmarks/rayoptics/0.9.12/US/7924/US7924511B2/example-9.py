"""US7924511B2/example-9: camera lens, 9 elements, 85 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 85 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.1219, 11.2, (1.603, 65.47)),  # 1
    (383.8573, 0.1, None),
    (43.0298, 7.6, (1.804, 46.58)),
    (65.1701, 4.19, None),
    (168.3702, 2.3, (1.6727, 32.11)),  # 5
    (28.3841, 10.7, None),
    (0.0, 14.76993, None),  # 7: stop
    (51.6258, 3.6, (1.795, 45.3)),
    (-11753.424, 3.3, None),
    (-52.1126, 1.5, (1.60342, 38)),  # 10
    (49.5651, 6.0, None),
    (-41.8483, 1.4, (1.64769, 33.79)),
    (62.8163, 7.3, (1.8061, 40.94)),
    (-40.3613, 0.1, None),
    (92.9455, 3.4, (1.6516, 58.54)),  # 15
    (-164.6403, 2.60043, None),
    (306.5836, 2.0, (1.7725, 49.61)),
    (819.5894, 38.110085, None),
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

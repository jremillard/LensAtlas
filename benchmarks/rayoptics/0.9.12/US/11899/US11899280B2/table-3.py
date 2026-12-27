"""US11899280B2/table-3: camera lens, 12 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-90.774, 1.2, (1.801, 34.97)),  # 1
    (27.804, 9.091, None),
    (47.504, 7.394, (1.72, 46.02)),
    (-40.398, 4.449, None),
    (24.335, 3.315, (1.859, 22.73)),  # 5
    (37.04, 0.351, None),
    (18.942, 5.655, (1.497, 81.54)),
    (-136.703, 0.8, (1.6134, 44.27)),
    (13.033, 5.655, None),
    (0.0, 4.832, None),  # 10: stop
    (-15.908, 1.5, (1.8548, 24.8)),
    (35.459, 4.954, (1.497, 81.54)),
    (-18.095, 0.15, None),
    (55.112, 1.0, (1.801, 34.97)),
    (19.996, 5.734, (1.9053, 35.04)),  # 15
    (-33.259, 0.3, None),
    (19.042, 6.271, (1.4388, 94.94)),
    (-19.042, 1.0, (1.5174, 52.2)),
    (14.49, 3.615, None),
    (36.504, 2.785, (1.744, 44.79)),  # 20
    (325.761, 14.82, None),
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
print(json.dumps(out))

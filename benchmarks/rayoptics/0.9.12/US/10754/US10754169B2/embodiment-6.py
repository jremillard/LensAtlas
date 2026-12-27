"""US10754169B2/embodiment-6: telephoto lens, 13 elements, 133.33 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 133.33 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (141.813, 4.48, (1.48749, 70.2)),  # 1
    (491.458, 0.15, None),
    (56.484, 10.55, (1.497, 81.5)),
    (381.471, 0.15, None),
    (54.999, 5.71, (1.91082, 35.3)),  # 5
    (96.809, 5.85, None),
    (190.264, 2.4, (1.738, 32.3)),
    (33.171, 30.83, None),
    (102.541, 1.2, (1.62588, 35.7)),
    (31.268, 6.83, (1.7725, 49.6)),  # 10
    (269.228, 3.57, None),
    (0.0, 1.5, None),  # 12: stop
    (65.441, 3.43, (1.883, 40.8)),
    (246.305, 2.0, None),
    (168.998, 1.0, (1.883, 40.8)),  # 15
    (32.232, 5.22, None),
    (-40.462, 5.07, (1.80809, 22.8)),
    (-18.896, 1.0, (1.72047, 34.7)),
    (114.908, 2.46, None),
    (83.409, 9.28, (1.60311, 60.6)),  # 20
    (-24.529, 1.2, (1.84666, 23.8)),
    (-40.723, 0.15, None),
    (104.186, 4.12, (1.84666, 23.9)),
    (-900.15, 53.95, None),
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

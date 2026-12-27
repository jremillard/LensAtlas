"""US11307382B2/example-5: camera lens, 11 elements, 71.09 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 71.09 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.307, 4.81, (1.58718, 69)),  # 1
    (2917.36, 0.15, None),
    (37.731, 4.94, (1.69213, 58)),
    (95.607, 8.7, None),
    (-272.228, 1.2, (1.71526, 29.2)),  # 5
    (30.833, 9.29, None),
    (0.0, 4.0, None),  # 7: stop
    (71.548, 3.52, (1.77456, 49.4)),
    (-93.145, 2.5, None),
    (-141.581, 2.85, (1.92286, 20.9)),  # 10
    (-35.153, 1.0, (1.72051, 36.1)),
    (35.617, 2.27, None),
    (34.846, 8.2, (1.88165, 37.7)),
    (-43.732, -0.03, None),
    (-45.039, 1.6, (1.74258, 27.9)),  # 15
    (18.0, 11.98, (1.66976, 32.3)),
    (89.462, 7.0, None),
    (-24.504, 1.6, (1.80803, 22.8)),
    (-47.02, 0.15, None),
    (133.582, 3.73, (1.98464, 28)),  # 20
    (-195.679, 13.028209, None),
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

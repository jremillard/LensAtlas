"""US8040618B2/example-5: camera lens, 6 elements, 4.53 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.53 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.89, 2.2, (1.90366, 31.3)),  # 1
    (2.841, 3.49, None),
    (132.4, 1.6, (1.84666, 23.8)),
    (-5.986, 1.4, None),
    (0.0, 1.0, None),  # 5: stop
    (-5.038, 0.95, (1.92286, 18.9)),
    (32.78, 0.75, None),
    (-243.3, 1.74, (1.755, 52.3)),
    (-5.319, 0.2, None),
    (8.582, 2.22, (1.788, 47.4)),  # 10
    (-10.42, 1.19, None),
    (-5.612, 0.7, (1.92286, 18.9)),
    (-10.0, 4.69, None),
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

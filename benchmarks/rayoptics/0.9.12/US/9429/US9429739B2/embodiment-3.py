"""US9429739B2/embodiment-3: camera lens, 6 elements, 2.402 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.402 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0, 0.7, (1.79, 54.32)),  # 1: stop
    (2.98, 2.04, None),
    (5.336, 0.6, (2.05, 46)),
    (2.98, 3.477516, None),
    (-14.021, 1.4, (1.8366, 25.2)),  # 5
    (-5.154, 0.18765, None),
    (0.0, 0.4, None),
    (0.0, 2.996662, None),
    (871.324, 1.4, (1.6088, 70.84)),
    (-7.966, 0.1, None),  # 10
    (12.661, 0.6, (1.9467, 22.32)),
    (4.069, 4.3, (1.7696, 65.29)),
    (-16.77, 4.0, None),
    (0.0, 0.75, (1.5168, 64.2)),
    (0.0, 0.99, None),  # 15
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

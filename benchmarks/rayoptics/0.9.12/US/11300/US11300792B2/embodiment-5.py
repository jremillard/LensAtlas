"""US11300792B2/embodiment-5: camera lens, 5 elements, 16.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.847, 4.773, (1.734, 51.494)),  # 1: stop
    (-64.779, 0.1789, None),
    (12.51, 3.42, (1.631, 23.416)),
    (5.116, 2.783, None),
    (14.5, 6.3713, (1.622, 53.199)),  # 5
    (-50.44, 0.3346, None),
    (18.867, 4.39, (1.4565, 90.2697)),
    (-19.97, 0.103, None),
    (9.3285, 1.497, (1.6497, 21.45)),
    (5.1716, 3.1349, None),  # 10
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

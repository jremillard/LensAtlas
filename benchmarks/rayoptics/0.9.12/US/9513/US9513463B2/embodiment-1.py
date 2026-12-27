"""US9513463B2/embodiment-1: camera lens, 4 elements, 1.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.443, 0.475, (1.545, 56.1)),  # 1: stop
    (-1.339, 0.03, None),
    (16.227, 0.2, (1.64, 23.2)),
    (1.366, 0.157, None),
    (-1.844, 0.448, (1.545, 56.1)),  # 5
    (-0.766, 0.03, None),
    (0.755, 0.332, (1.545, 56.1)),
    (0.459, 0.228, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.292, None),  # 10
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

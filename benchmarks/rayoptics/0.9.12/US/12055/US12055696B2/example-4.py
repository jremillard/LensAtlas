"""US12055696B2/example-4: camera lens, 8 elements, 0.188 mm, f/3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 20.0
STOP = 12
EPD = 0.188 / 3.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.3729, 0.351, (1.883, 40.76)),  # 1
    (7.1077, 2.805, None),
    (6.4585, 0.283, (1.883, 40.76)),
    (3.5804, 2.311, None),
    (5.3734, 0.3, (1.883, 40.76)),  # 5
    (1.5445, 1.8, None),
    (-25.0294, 1.312, (1.90781, 19.55)),
    (-1.3892, 0.3, (2.0048, 27.95)),
    (1.3892, 1.305, None),
    (2.0155, 1.071, (1.93376, 33.84)),  # 10
    (-20.1876, 0.341, None),
    (0.0, 0.105, None),  # 12: stop
    (1.3475, 1.208, (1.7721, 45.23)),
    (-0.5061, 0.643, (1.95906, 17.47)),
    (-1.7832, 0.393, None),  # 15
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.03, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

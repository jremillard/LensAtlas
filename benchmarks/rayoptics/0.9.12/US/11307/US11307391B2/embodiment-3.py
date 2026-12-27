"""US11307391B2/embodiment-3: telephoto lens, 7 elements, 125.92 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 125.92 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.194, 8.884, (1.84666, 23.78)),  # 1
    (1523.994, 6.414, None),
    (46.967, 13.028, (1.497, 81.61)),
    (-205.07, 2.702, (1.85478, 24.8)),
    (38.316, 8.519, None),  # 5
    (41.665, 9.008, (1.72916, 54.67)),
    (-903.566, 2.438, None),
    (-318.152, 2.107, (1.85883, 30)),
    (39.118, 18.497, None),
    (0.0, 9.254, None),  # 10: stop
    (138.564, 6.703, (1.85883, 30)),
    (-64.449, 21.202, None),
    (-52.467, 1.282, (1.8061, 33.27)),
    (-181.546, 34.799, None),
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

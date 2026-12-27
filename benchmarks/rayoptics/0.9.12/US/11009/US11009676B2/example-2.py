"""US11009676B2/example-2: camera lens, 9 elements, 36.019 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 36.019 / 1.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.68409, 2.659, (1.83481, 42.72)),  # 1
    (96.72661, 0.2, None),
    (18.60318, 5.183, (1.618, 63.33)),
    (-53.1114, 0.81, (1.54072, 47.23)),
    (12.03665, 4.547, None),  # 5
    (0.0, 5.353, None),  # 6: stop
    (-14.25088, 1.62, (1.61293, 37)),
    (19.92789, 8.0, (1.618, 63.33)),
    (-22.47644, 0.2, None),
    (203.35067, 3.511, (1.83481, 42.72)),  # 10
    (-41.27145, 2.79, None),
    (-17.81903, 4.662, (1.84666, 23.78)),
    (-20.44061, 0.1, None),
    (52.53768, 5.57, (1.618, 63.33)),
    (-42.34645, 6.07, None),  # 15
    (-30.22328, 1.0, (1.7552, 27.51)),
    (2525252.52525, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.231, None),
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

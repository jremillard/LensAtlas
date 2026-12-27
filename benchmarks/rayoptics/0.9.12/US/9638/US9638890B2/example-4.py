"""US9638890B2/example-4: wide-angle lens, 11 elements, 4.094 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 4.094 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.83411, 2.741, (1.51633, 64.14)),  # 1
    (89.60864, 0.1, None),
    (17.62935, 1.75, (1.80518, 25.42)),
    (5.69786, 3.87, None),
    (-25.73877, 1.0, (1.63061, 59.97)),  # 5
    (6.89109, 1.997, None),
    (26.75278, 5.01, (1.73942, 29.55)),
    (5.3858, 4.5, (1.76904, 27.9)),
    (-16.08917, 0.1, None),
    (379.80485, 1.577, (1.66072, 32.91)),  # 10
    (-96.84457, 3.321, None),
    (0.0, 2.237, None),  # 12: stop
    (-60.48376, 3.018, (1.48749, 70.24)),
    (-5.9521, 1.002, (1.84666, 23.78)),
    (-11.19595, 0.2, None),  # 15
    (21.24954, 2.409, (1.71299, 53.87)),
    (-24.76665, 0.1, None),
    (11.29793, 0.845, (1.90366, 31.31)),
    (6.23711, 3.572, (1.497, 81.54)),
    (0.0, 5.0, None),  # 20
    (0.0, 0.9, (1.51633, 64.14)),
    (0.0, 2.422, None),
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

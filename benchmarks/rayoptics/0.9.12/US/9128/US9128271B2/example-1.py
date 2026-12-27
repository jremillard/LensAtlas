"""US9128271B2/example-1: wide-angle lens, 17 elements, 1 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.4609, 0.45, (1.83481, 42.73)),  # 1
    (6.3909, 0.01, None),
    (2.1006, 0.09, (1.834, 37.16)),
    (1.1634, 0.38, None),
    (2.0842, 0.07, (1.834, 37.16)),  # 5
    (1.024, 0.47, None),
    (-19.5647, 0.06, (1.834, 37.16)),
    (1.2659, 0.26, None),
    (37.3869, 0.26, (1.69895, 30.13)),
    (-2.6868, 0.01, None),  # 10
    (4.8307, 0.78, (1.48749, 70.23)),
    (-0.9277, 0.07, (1.85026, 32.27)),
    (-1.1884, 0.06, None),
    (-2.0818, 0.97, (1.48749, 70.23)),
    (-1.3653, 0.16, None),  # 15
    (0.0, 0.24, None),  # 16: stop
    (-1.1638, 0.06, (1.54814, 45.79)),
    (2.1582, 0.36, (1.84661, 23.78)),
    (-2.274, 0.29, None),
    (-4.134, 0.24, (1.497, 81.54)),  # 20
    (-1.0945, 0.08, (1.84661, 23.78)),
    (-1.6544, 0.05, None),
    (3.4492, 0.32, (1.497, 81.54)),
    (-1.5768, 0.06, (1.84661, 23.78)),
    (-5.2658, 0.15, None),  # 25
    (2.8519, 0.06, (1.84661, 23.78)),
    (1.5215, 0.17, None),
    (3.3169, 0.53, (1.61272, 58.72)),
    (-1.2464, 0.16, (1.90366, 31.32)),
    (-2.482, 0.3, None),  # 30
    (0.0, 0.14, (1.51632, 64)),
    (0.0, 1.13, None),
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

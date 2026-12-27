"""US9201213B2/example-6: telephoto lens, 11 elements, 1 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.0642017, 0.02062, (1.58144, 40.75)),  # 1
    (0.5085165, 0.11492, None),
    (0.6317055, 0.08251, (1.8, 29.84)),
    (6.8173768, 0.00206, None),
    (0.3987793, 0.14564, (1.497, 81.54)),  # 5
    (16.8650236, 0.0553, None),
    (3.4764624, 0.01547, (1.6668, 33.05)),
    (0.2909902, 0.11119, None),
    (-0.6126875, 0.02062, (1.51742, 52.43)),
    (0.2954432, 0.13256, (1.43875, 94.93)),  # 10
    (-0.6557125, 0.02062, None),
    (0.0, 0.14892, None),  # 12: stop
    (0.4392788, 0.05154, (1.497, 81.54)),
    (-2.9032951, 0.03284, None),
    (1.0384115, 0.10308, (1.58913, 61.14)),  # 15
    (-0.3716181, 0.01546, (1.71736, 29.52)),
    (0.3932337, 0.10308, None),
    (0.6966758, 0.10818, (1.80518, 25.42)),
    (-0.5527062, 0.10308, None),
    (-0.4087779, 0.01546, (1.51742, 52.43)),  # 20
    (2.0186147, 0.05154, None),
    (0.0, 0.02371, (1.51632, 64)),
    (0.0, 0.2277, None),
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

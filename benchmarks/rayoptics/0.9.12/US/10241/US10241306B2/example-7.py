"""US10241306B2/example-7: telephoto lens, 18 elements, 391.993 mm, f/4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 391.993 / 4.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (220.04, 11.0, (1.48749, 70.23)),  # 1
    (999.794, 47.274, None),
    (73.569, 14.711, (1.497, 81.61)),
    (335.054, 23.909, None),
    (156.055, 3.2, (1.6968, 55.53)),  # 5
    (43.325, 14.083, (1.437, 95.1)),
    (289.382, 1.115, None),
    (74.512, 12.006, (1.497, 81.61)),
    (-120.52, 2.8, (1.7725, 49.6)),
    (74.646, 36.356, None),  # 10
    (84.036, 6.051, (1.58267, 46.42)),
    (-640.863, 13.5, None),
    (0.0, 19.0, None),  # 13: stop
    (-216.858, 2.2, (1.63493, 23.9)),
    (-61.068, 0.395, None),  # 15
    (-54.861, 1.0, (1.53071, 55.69)),
    (29.841, 29.045, None),
    (28.827, 1.0, (1.8081, 22.76)),
    (21.247, 5.809, (1.48749, 70.23)),
    (-159.14, 3.6, None),  # 20
    (533.374, 3.6, (1.8081, 22.76)),
    (-38.8, 0.9, (1.6968, 55.53)),
    (29.423, 3.49, None),
    (-59.334, 0.9, (1.7725, 49.6)),
    (73.393, 3.3, None),  # 25
    (64.162, 6.5, (1.61293, 37)),
    (-36.886, 2.5, (1.8081, 22.76)),
    (-62.001, 3.663, None),
    (52.8, 9.0, (1.65412, 39.68)),
    (-38.248, 2.5, (1.8081, 22.76)),  # 30
    (-178.24, 39.125659, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -2.3853e-06, -3.7627e-09, 1.6575e-12),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

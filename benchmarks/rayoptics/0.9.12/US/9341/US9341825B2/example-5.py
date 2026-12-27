"""US9341825B2/example-5: wide-angle lens, 10 elements, 12.36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.537, 3.0, (1.83481, 42.72)),  # 1
    (12.683, 8.11, None),
    (3231.806, 1.7, (1.7725, 49.62)),
    (14.805, 4.5, None),
    (33.642, 3.21, (1.84666, 23.78)),  # 5
    (374.122, 14.244, None),
    (26.177, 1.0, (1.84666, 23.78)),
    (15.716, 4.0, (1.60342, 38.01)),
    (-230.085, 12.668, None),
    (0.0, 2.5, None),  # 10: stop
    (14.289, 3.0, (1.497, 81.61)),
    (304.443, 2.55, None),
    (19.022, 2.4, (1.48749, 70.44)),
    (-33.561, 1.2, None),
    (-20.891, 1.2, (1.883, 40.8)),  # 15
    (14.528, 6.5, (1.48749, 70.44)),
    (-15.186, 1.0, None),
    (-22.568, 1.5, (1.7725, 49.62)),
    (-38.034, 21.631377, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.82208e-05, -1.70632e-07, 7.83184e-10, -2.30535e-12),
    4: (0.0, -3.54777e-05, -2.90803e-07, 4.57762e-11, -6.09647e-12),
    19: (0.0, 6.71962e-05, 3.58213e-07, -3.76745e-11, 1.81612e-11),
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
print(json.dumps(out))

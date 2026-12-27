"""US10955645B2/embodiment-3: camera lens, 10 elements, 8.461 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.461 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.22, 0.984, (1.729, 54.7)),  # 1
    (7.437, 1.857, None),
    (8.559, 1.341, (1.535, 55.7)),
    (4.717, 4.271, None),
    (-44.47, 0.8, (1.487, 70.4)),  # 5
    (-372.407, 0.5, None),
    (56.885, 1.693, (1.755, 27.6)),
    (-184.991, 4.035, None),
    (17.082, 2.218, (1.744, 44.8)),
    (-17.082, 0.8, (1.64, 34.5)),  # 10
    (-284.621, 0.531, None),
    (0.0, 1.291, None),  # 12: stop
    (100.0, 1.889, (1.678, 55.3)),
    (-18.468, 0.507, None),
    (18.453, 2.868, (1.62, 60.3)),  # 15
    (-9.282, 1.616, (1.755, 27.6)),
    (16.02, 0.909, None),
    (76.559, 2.032, (1.535, 55.7)),
    (-19.613, 2.0, None),
    (0.0, 0.84, (1.517, 64.2)),  # 20
    (0.0, 7.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.519, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.030384, -5.4565e-05, -3.3034e-06, 1.2607e-08),
    4: (-0.61329, 2.0512e-04, -6.2421e-06, 1.8682e-07),
    18: (0.0, -9.8714e-05, 4.1953e-06, -1.2804e-07),
    19: (0.0, 3.617e-04, 6.1424e-06, -3.5358e-08),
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

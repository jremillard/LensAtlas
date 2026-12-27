"""US8665533B2/embodiment-1: camera lens, 5 elements, 6.5 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.5 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (92.437, 0.5, (1.517, 52.1)),  # 1
    (4.789, 1.088, None),
    (5.743, 1.426, (1.821, 24.1)),
    (7.271, 10.541, None),
    (0.0, 0.0, None),  # 5: stop
    (3.898, 1.396, (1.768, 49.2)),
    (-18.813, 0.11, None),
    (8.631, 0.762, (1.821, 24.1)),
    (2.83, 4.664, None),
    (200.0, 1.408, (1.883, 40.8)),  # 10
    (-14.939, 2.985, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.690644, -2.061899e-05, -6.329558e-06, -1.533885e-06, 7.263593e-08),
    4: (-9.233583, 2.151908e-03, -1.988188e-04, 7.151402e-06, -1.177426e-07),
    6: (-1.040585, 8.50799e-04, -1.052304e-06, -1.893851e-05, 0.0),
    8: (0.711831, -3.961101e-03, 5.045714e-04, 0.0, 0.0),
    9: (-1.0, 1.642222e-03, 1.147907e-03, -4.533634e-05, 0.0),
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

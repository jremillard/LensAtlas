"""US8861095B2/example-6: miniature camera lens, 6 elements, 4.11 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.11 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.552, 0.686, (1.535, 56.1)),  # 1
    (-22.004, 0.055, None),  # 2: stop
    (10.096, 0.26, (1.6355, 24)),
    (2.181, 0.581, None),
    (-17.376, 0.283, (1.6355, 24)),  # 5
    (-16.412, 0.062, None),
    (-9.699, 0.348, (1.535, 56.1)),
    (-13.337, 0.041, None),
    (-8.558, 0.38, (1.535, 56.1)),
    (-5.778, 0.084, None),  # 10
    (1.785, 0.818, (1.535, 56.1)),
    (1.591, 0.2, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.91, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.767e-03, 3.088e-03, 1.608e-02, -7.735e-02, 9.643e-02, -4.41e-02, 0.0),
    2: (0.0, -3.573e-02, 1.693e-01, -2.785e-01, 1.771e-01, 1.62e-02, -6.102e-02, 0.0),
    3: (0.0, -8.316e-02, 2.926e-01, -5.513e-01, 7.063e-01, -5.504e-01, 1.834e-01, 0.0),
    4: (0.0, -4.204e-02, 1.608e-01, -2.128e-01, 3.952e-01, -5.064e-01, 2.762e-01, 0.0),
    5: (0.0, -6.828e-02, -2.723e-01, 4.939e-01, -6.149e-01, 5.947e-01, -2.528e-01, 0.0),
    6: (0.0, -7.912e-02, -2.01e-01, 2.598e-01, -8.081e-02, 0.0, 0.0, 0.0),
    7: (0.0, -2.946e-01, 5.469e-01, -3.988e-01, 1.42e-01, -2.145e-02, 0.0, 0.0),
    8: (0.0, -4.228e-01, 7.864e-01, -8.057e-01, 5.235e-01, -2.07e-01, 4.483e-02, -4.098e-03),
    9: (0.0, 3.027e-01, -3.065e-01, 1.083e-01, -1.408e-02, 2.161e-03, -1.109e-03, 1.731e-04),
    10: (0.0, 3.516e-01, -2.983e-01, 1.102e-01, -1.422e-02, -4.752e-03, 1.986e-03, -1.991e-04),
    11: (-0.7985, -2.713e-01, 1.64e-01, -6.532e-02, 1.103e-02, 2.609e-04, -2.644e-04, 1.971e-05),
    12: (-5.816, -8.929e-02, 2.946e-02, -5.106e-03, -1.94e-03, 1.156e-03, -2.087e-04, 1.317e-05),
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

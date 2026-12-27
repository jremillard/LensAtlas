"""US10338355B2/embodiment-1: miniature camera lens, 3 elements, 1.87 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.87 / 2.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.601, 0.62, (1.567, 30.2)),  # 1
    (-2.379, -0.039, None),
    (0.0, 0.551, None),  # 3: stop
    (-0.644, 0.296, (1.635, 20.4)),
    (-0.48, 0.035, None),  # 5
    (2.258, 0.421, (1.635, 20.4)),
    (0.763, 0.5, None),
    (0.0, 0.21, (1.509, 64.2)),
    (0.0, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.2356, -1.851e-01, -5.1506e-02, -5.6881e-01, 6.0148e-01, 0.0, 0.0, 0.0),
    2: (4.607, -4.9539e-01, 3.6995e+00, -2.1811e+01, 4.9523e+01, 0.0, 0.0, 0.0),
    4: (-6.98, -2.657e+00, 5.7899e+00, -3.3254e+01, 4.0216e+02, -1.3893e+03, 1.503e+03, 0.0),
    5: (-8.5532, -6.1467e+00, 4.6923e+01, -2.5934e+02, 8.714e+02, -1.4452e+03, 9.1666e+02, -2.2556e+00),
    6: (-20.716, -6.7233e-01, 2.9635e+00, -7.535e+00, 1.2806e+01, -1.3791e+01, 8.4612e+00, 0.0),
    7: (-8.6803, -2.5359e-01, 2.0425e-01, 3.1201e-01, -1.0616e+00, 1.1679e+00, -5.6373e-01, 9.5664e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

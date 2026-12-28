"""US8724235B2/embodiment-9: miniature camera lens, 3 elements, 2.03 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.03 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.09671, 0.519, (1.592, 68.4)),  # 1
    (-1.22028, -0.061, None),
    (0.0, 0.392, None),  # 3: stop
    (-0.53871, 0.312, (1.65, 21.4)),
    (-0.81888, 0.177, None),  # 5
    (1.66944, 0.554, (1.535, 56.3)),
    (1.23015, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, -8.39365e-02, -2.53474e+00, 5.38057e+00, -1.4544e+01, 2.02833e+01, -1.3319e+02, 3.62824e+01),
    2: (-3.42622, -7.99623e-01, 4.04376e-01, -4.62683e-01, -7.22216e-01, -4.31792e-03, -1.46219e-02, -1.29655e-02),
    4: (-3.73846, -1.48121e+00, 6.74584e+00, 3.17132e+01, -1.94391e+02, 2.33924e+02, -4.52054e-03, -7.38469e-02),
    5: (-1.93657, -4.27612e-02, 2.51028e-01, 1.07546e+01, 2.03525e+01, -1.74577e+02, 2.4234e+02, -7.57803e+01),
    6: (-11.2363, -9.12753e-01, 1.17067e+00, -7.68269e-01, 4.86232e-01, -1.25649e-01, -3.94104e-01, -5.23459e-01),
    7: (-5.45217, -4.68042e-01, 4.2423e-01, -2.87332e-01, 6.03333e-02, 2.40498e-02, 6.30954e-03, -1.79405e-02),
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

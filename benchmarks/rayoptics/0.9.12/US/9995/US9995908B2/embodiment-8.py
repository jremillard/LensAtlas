"""US9995908B2/embodiment-8: miniature camera lens, 4 elements, 3.22 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.22 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.3, 0.556, (1.434, 94.8)),  # 1
    (7.65, 0.041, None),
    (0.0, 0.541, None),  # 3: stop
    (-1.707, 0.23, (1.671, 19.5)),
    (-3.529, 0.233, None),  # 5
    (2.607, 0.521, (1.544, 55.9)),
    (-5.961, 0.373, None),
    (1.748, 0.493, (1.544, 55.9)),
    (0.995, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.95397, 1.2684e-02, 3.2375e-01, -1.383e+00, 3.0274e+00, -3.1821e+00, 1.1812e+00, 0.0),
    2: (87.257, -8.2154e-02, 2.1682e-01, -1.0609e+00, 1.8253e+00, -1.8199e+00, 5.6596e-01, 0.0),
    4: (-20.395, -8.8566e-01, 1.5126e+00, -3.2847e+00, 5.5129e+00, -4.4741e+00, 1.4022e+00, 0.0),
    5: (-32.531, -5.3477e-01, 2.4173e-01, 5.516e-01, -1.3565e+00, 1.6287e+00, -6.3978e-01, 0.0),
    6: (-1.3048, -6.1793e-02, -2.8766e-01, 6.0092e-01, -5.8777e-01, 3.1539e-01, -9.0716e-02, 1.0923e-02),
    7: (-13.226, 1.1339e-01, -3.7134e-01, 4.5638e-01, -2.9227e-01, 1.052e-01, -2.0354e-02, 1.6333e-03),
    8: (-3.1628, -3.377e-01, 1.9519e-02, 1.0723e-01, -5.6358e-02, 1.2932e-02, -1.4522e-03, 6.4824e-05),
    9: (-3.5121, -1.8736e-01, 8.3919e-02, -2.295e-02, 2.732e-03, 1.4849e-04, -6.3753e-05, 3.9779e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

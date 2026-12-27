"""US9244254B2/example-4: miniature camera lens, 3 elements, 2.53 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.53 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.03, 0.411, (1.5346, 56.1)),  # 1: stop
    (1.943, 0.271, None),
    (34.804, 0.25, (1.5438, 55.6)),
    (-22.62, 0.374, None),
    (1.761, 0.872, (1.5346, 56.1)),  # 5
    (1.707, 0.12, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.408e-02, 7.889e-01, -3.881e+00, -1.795e+01, 8.232e+01, 3.127e+02, -1.189e+03),
    2: (0.0, -1.966e-02, 2.825e-01, 3.307e+00, -1.174e+01, -2.719e+01, 1.322e+02, -8.942e+01),
    3: (0.0, -9.018e-01, 4.135e+00, -1.706e+01, 3.533e+01, -2.052e+01, 1.076e+01, -6.001e+01),
    4: (0.0, -1.068e+00, 2.993e+00, -7.375e+00, 1.014e+01, -2.235e+00, 1.786e+00, -4.567e+00),
    5: (0.0, -6.657e-01, 3.202e-01, -1.582e-01, -2.109e-01, 3.145e-01, 2.067e-02, -7.033e-02),
    6: (0.0, -2.519e-01, 1.75e-02, 3.163e-02, -1.182e-02, -7.73e-03, 5.276e-03, -8.944e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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

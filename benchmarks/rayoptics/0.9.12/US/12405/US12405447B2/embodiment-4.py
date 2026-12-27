"""US12405447B2/embodiment-4: wide-angle lens, 8 elements, 2.4 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.4 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.207, 0.8, (1.804, 46.6)),  # 1
    (3.1813, 2.34, None),
    (-4.8365, 0.894, (1.544, 56)),
    (-40.2123, 2.267, None),
    (0.0, 0.059, None),  # 5: stop
    (12.4841, 1.05, (1.788, 47.4)),
    (-6.4001, 0.674, None),
    (-32.7203, 1.058, (1.544, 56)),
    (-6.5627, 0.197, None),
    (0.0, -0.097, None),  # 10
    (5.7679, 1.78, (1.804, 46.6)),
    (-5.7679, 0.005, (1.55, 43.9)),
    (-5.7679, 0.6, (1.923, 18.9)),
    (4.6943, 0.32, None),
    (5.8014, 1.178, (1.544, 56)),  # 15
    (-29.3593, 1.5, None),
    (0.0, 0.7, (1.516, 64.1)),
    (0.0, 0.668, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0646676, 2.05475e-02, -2.00241e-03, 1.68182e-04, -1.00741e-05, 2.90778e-07),
    4: (-89.8925, 2.79969e-02, -5.42495e-04, 2.54382e-04, 4.39808e-06, 4.83841e-06),
    8: (0.0, 5.43235e-03, 1.06867e-03, -5.46384e-05, 5.40009e-07, 0.0),
    9: (0.0, 5.38514e-03, 1.07361e-03, 4.06073e-05, -9.44602e-07, 0.0),
    15: (0.665972, -5.50195e-03, 6.25615e-04, -5.17976e-05, 6.30927e-06, -5.2391e-07),
    16: (-74.4391, -1.87932e-03, 3.75433e-04, -5.12606e-06, 5.52829e-06, -5.12958e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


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

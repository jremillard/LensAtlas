"""US12411312B2/embodiment-10: miniature camera lens, 2 elements, 1.39 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.39 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.138, None),  # 1: stop
    (0.4622, 0.527, (1.581, 30.055)),
    (0.8817, 0.107, None),
    (0.0, 0.105, None),
    (-1.123, 0.461, (1.655, 18.4)),  # 5
    (-1.8577, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.25654, 1.37546e+00, 6.48977e+00, -1.14033e+02, 2.00792e+03, -1.828e+04, 8.93033e+04, -1.7384e+05),
    3: (-19.2059, 4.93535e+00, 2.32361e+01, -2.74311e+03, 1.08056e+05, -1.98174e+06, 1.78199e+07, -5.56941e+07),
    5: (-31.8249, -5.99261e+00, -3.51464e+01, 2.35681e+03, -8.14647e+04, 1.29913e+06, -1.03223e+07, 2.86263e+07),
    6: (-3.15162, -8.49383e-01, -3.15199e+00, -2.23302e+01, 3.73038e+02, -2.35241e+03, 6.8443e+03, -8.02406e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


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

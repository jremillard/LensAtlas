"""US8576496B2/embodiment-3: miniature camera lens, 2 elements, 2.66 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.66 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.035, None),  # 1: stop
    (1.419, 0.969, (1.53, 55.8)),
    (-5.019, 0.531, None),
    (-23.855, 0.969, (1.65, 21.4)),
    (2.656, 0.3, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.94314, -2.1873e-01, 2.0201e+00, -1.1907e+01, 3.4829e+01, -4.4782e+01, 0.0),
    3: (9.0, -2.8455e-01, 2.74e-01, -1.6869e+00, 2.3206e+00, -1.5103e+00, 0.0),
    4: (-1.0, -5.1751e-01, -1.2069e+00, 9.8236e+00, -4.6053e+01, 9.7114e+01, -8.8882e+01),
    5: (-3.5363, -2.2062e-01, 1.6812e-01, -1.8745e-01, 1.3442e-01, -5.6192e-02, 9.8826e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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

"""US9798105B2/embodiment-5: wide-angle lens, 4 elements, 1.54 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.54 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.462, 2.322, (1.535, 56.3)),  # 1
    (2.447, 3.077, None),
    (-6.024, 2.3, (1.66, 20.4)),
    (10.255, 0.054, None),
    (0.0, 0.181, None),  # 5: stop
    (1.437, 1.236, (1.535, 56.3)),
    (-1.16, 0.131, None),
    (139.354, 0.438, (1.634, 23.8)),
    (1.62, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.25, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.174, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-99.0, 1.3691e-02, -7.1669e-04, 1.4549e-05, -8.7905e-08, 0.0),
    2: (-15.373, 1.215e-01, -1.4282e-02, 6.0079e-04, 0.0, 0.0),
    3: (-1.0, -2.9611e-02, -2.1722e-03, 4.817e-03, -9.3341e-04, 0.0),
    4: (50.0, -1.5214e-01, 2.1564e-01, -1.2576e-01, 9.1042e-03, 0.0),
    6: (-3.005, -9.4133e-02, 9.3188e-02, -8.7724e-02, 0.0, 0.0),
    7: (-1.6778, 1.7812e-02, -1.4595e-01, 1.3354e-01, -5.9867e-02, 0.0),
    8: (1.9139, -1.4161e-01, -3.2957e-02, 1.0639e-01, -4.1755e-02, 6.8161e-03),
    9: (-4.9937, -8.613e-02, 7.4401e-02, -2.0314e-02, 8.6216e-03, -1.4211e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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

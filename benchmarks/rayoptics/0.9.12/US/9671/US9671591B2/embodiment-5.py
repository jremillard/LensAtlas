"""US9671591B2/embodiment-5: miniature camera lens, 7 elements, 4.77 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.77 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (2.64, 0.567, (1.544, 55.9)),
    (15.733, 0.058, None),
    (46.28, 0.27, (1.608, 25.7)),
    (8.093, 0.183, None),  # 5
    (2.446, 0.185, (1.608, 25.7)),
    (2.271, 0.29, None),
    (19.686, 0.66, (1.544, 55.9)),
    (-3.345, 0.053, None),
    (-13.94, 0.3, (1.608, 25.7)),  # 10
    (6.673, 0.492, None),
    (-40.234, 0.946, (1.544, 55.9)),
    (-1.745, 0.451, None),
    (-10.057, 0.6, (1.514, 56.8)),
    (1.55, 0.6, None),  # 15
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.43271, -6.736e-03, 1.1231e-02, -1.2117e-02, -4.3429e-03, 1.3157e-02, -5.5323e-03),
    3: (-10.144, -9.6166e-02, 7.9768e-02, -1.6616e-02, -1.5309e-02, 1.6502e-02, -8.0878e-03),
    4: (0.0, -8.9886e-02, 1.0015e-01, -3.557e-02, -4.28e-03, 8.5799e-03, -5.4479e-03),
    5: (-1.0, -2.5711e-02, 2.8035e-02, -2.2133e-02, 5.5664e-03, -3.1647e-03, 5.8623e-04),
    6: (-6.8347, -3.1998e-02, -2.0165e-02, -6.6237e-03, -1.1782e-03, 0.0, 0.0),
    7: (-2.2884, -5.5759e-02, 1.6019e-03, -8.9913e-03, 1.7552e-03, 0.0, 0.0),
    8: (-19.782, -2.5055e-02, 1.1191e-03, -1.0895e-03, -2.4391e-04, 1.9517e-04, 4.3996e-05),
    9: (-20.0, 2.4901e-02, -5.6742e-02, 1.0915e-02, 1.4093e-03, -1.5342e-04, -7.6618e-06),
    10: (-12.279, 8.7468e-02, -1.1241e-01, 6.7537e-02, -2.8202e-02, 7.9735e-03, -1.0523e-03),
    11: (-1.0, -1.4278e-03, -3.0796e-02, 2.0747e-02, -7.4854e-03, 1.6382e-03, -1.614e-04),
    12: (-7.4621, 3.6249e-02, -2.1733e-02, -3.3241e-04, 1.2865e-03, -2.8909e-04, 1.9534e-05),
    13: (-6.1424, -8.3522e-04, 1.1932e-02, -1.1756e-02, 3.3281e-03, -4.1769e-04, 2.3168e-05),
    14: (-1.1322, -2.8848e-02, -1.3697e-02, 5.3934e-03, -9.0001e-04, 1.0536e-04, -5.9314e-06),
    15: (-6.056, -2.9529e-02, 4.1553e-03, -3.9542e-04, 1.6252e-05, -2.1557e-07, 2.4365e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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

"""US8736977B2/embodiment-5: miniature camera lens, 5 elements, 3.94 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.94 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.98025, 0.789, (1.535, 56.3)),
    (-38.6961, 0.289, None),
    (-3.6567, 0.24, (1.634, 23.8)),
    (-50.0, 0.24, None),  # 5
    (-64.7668, 0.319, (1.544, 55.9)),
    (-37.1425, 0.306, None),
    (-7.4425, 0.586, (1.535, 56.3)),
    (-1.15985, 0.137, None),
    (-36.0542, 0.93, (1.535, 56.3)),  # 10
    (1.31128, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9336, 3.07126e-02, -1.89775e-02, 3.21488e-02, -4.5648e-02, 0.0, 0.0, 0.0),
    3: (-20.0, -3.74936e-02, -8.86817e-02, 2.14008e-02, -6.68893e-02, 0.0, 0.0, 0.0),
    4: (-10.3934, -8.89196e-02, -1.2715e-01, -7.64281e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-20.0, 3.44919e-03, -5.80349e-02, -1.44337e-02, 0.0, 0.0, 0.0, 0.0),
    6: (1.0, -9.4838e-02, 8.6065e-02, -1.46219e-02, -1.15431e-02, 0.0, 0.0, 0.0),
    7: (1.0, -1.05354e-01, 5.93414e-03, -4.24012e-03, 1.59284e-02, 0.0, 0.0, 0.0),
    8: (-4.27551, 6.53859e-02, -1.1484e-01, 8.74729e-02, -4.7713e-02, 1.06143e-02, 0.0, 0.0),
    9: (-3.46139, -4.69166e-02, 3.79035e-02, 8.02669e-03, -1.08863e-02, 7.07963e-03, -3.23759e-03, 5.53886e-04),
    10: (-20.0, -1.22557e-01, 4.94407e-02, -5.39386e-03, 1.04066e-03, -7.24957e-04, 1.05818e-04, 0.0),
    11: (-6.45205, -6.16826e-02, 2.12184e-02, -5.71782e-03, 8.78713e-04, -7.05166e-05, 1.93711e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

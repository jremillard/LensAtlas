"""US8335043B2/table-1: miniature camera lens, 5 elements, 6.16 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.16 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.875357, 1.328, (1.53, 55.8)),  # 1
    (1.265205, 1.932, None),
    (0.0, 0.07, None),  # 3: stop
    (5.470139, 0.811, (1.53, 55.8)),
    (7194.67097, 0.07, None),  # 5
    (4.331176, 1.351, (1.64, 60.1)),
    (-4.392633, 0.1, None),
    (-11.686665, 0.507, (1.65, 21.4)),
    (5.209464, 0.68, None),
    (3.185043, 0.651, (1.53, 55.8)),  # 10
    (2.814553, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.769, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.03286, 4.54889e-02, -1.28042e-02, 1.05708e-03, -2.47035e-05),
    2: (-1.6095, 3.20471e-02, -1.86184e-02, 2.03593e-03, 5.6958e-05),
    4: (16.4298, -1.26675e-03, -1.35269e-02, 9.61447e-03, -5.57727e-03),
    5: (-1508970000.0, 2.94663e-03, 1.11736e-03, -6.99908e-05, 5.87777e-05),
    8: (36.7474, -3.4108e-02, -1.44674e-05, 2.04694e-03, -1.50537e-04),
    9: (-68.5832, -8.64489e-03, -3.52037e-03, 7.61484e-04, 3.41826e-05),
    10: (-87.3125, -5.08651e-02, 2.1741e-02, -3.59485e-03, 2.39369e-04),
    11: (-200.0, -7.06759e-02, 1.69818e-02, -2.67181e-04, -1.04383e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

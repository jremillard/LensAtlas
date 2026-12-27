"""US9753254B2/embodiment-8: miniature camera lens, 4 elements, 7.31 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.31 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.895, 1.1, (1.535, 55.7)),
    (-10.413, 0.475, None),
    (-1.996, 0.25, (1.64, 23.3)),
    (-85.758, 1.91, None),  # 5
    (16.87, 0.645, (1.639, 23.5)),
    (-4.565, 0.088, None),
    (4.963, 0.318, (1.535, 55.7)),
    (1.812, 0.7, None),
    (0.0, 0.5, (1.517, 64.2)),  # 10
    (0.0, 1.018, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.5355, 2.6744e-02, 3.1043e-03, -6.4874e-04, 6.699e-04, -2.2534e-05, 0.0),
    3: (-3.4244, 1.8138e-02, 7.2859e-04, -2.4706e-03, 1.0979e-03, -1.7847e-04, 0.0),
    4: (0.039397, 3.4935e-01, -3.5869e-01, 2.7922e-01, -1.3077e-01, 2.6017e-02, 0.0),
    5: (90.0, 3.3028e-01, -2.8335e-01, 1.8955e-01, -4.7592e-02, -1.5281e-02, 1.0122e-02),
    6: (45.847, 2.9383e-02, -2.5609e-02, 1.0324e-02, -5.9882e-03, 1.4909e-03, -1.7228e-04),
    7: (-58.288, -7.3131e-03, -3.6647e-03, -6.659e-03, 3.0222e-03, -4.7542e-04, 6.9226e-06),
    8: (-79.846, -1.2576e-01, 3.1763e-02, 5.3728e-03, -2.363e-03, 2.3569e-04, -6.0119e-06),
    9: (-11.146, -8.4191e-02, 3.2044e-02, 2.9447e-04, -1.842e-03, 2.7302e-04, 3.9778e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

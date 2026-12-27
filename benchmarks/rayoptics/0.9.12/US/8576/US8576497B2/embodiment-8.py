"""US8576497B2/embodiment-8: miniature camera lens, 5 elements, 5.2 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.2 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.4988, 0.6, (1.544, 55.9)),  # 1
    (1.6354, 1.735, None),
    (-10.9456, 2.538, (1.544, 55.9)),
    (-4.3791, -0.33, None),
    (0.0, 0.395, None),  # 5: stop
    (5.6452, 2.9, (1.62, 60.3)),
    (-5.6452, 0.075, None),
    (9.1765, 0.35, (1.634, 23.8)),
    (2.77649, 0.349, None),
    (-8.1301, 0.5, (1.544, 55.9)),  # 10
    (-3.8709, 3.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 2.761, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.432769, 4.09442e-03, -1.31191e-03, -5.04974e-05, 6.66588e-06, 0.0, 0.0),
    2: (-0.793326, 2.49632e-02, -8.31598e-05, 5.7054e-04, -2.00381e-04, 0.0, 0.0),
    3: (0.0, 2.28987e-03, -4.6477e-04, 2.26941e-04, -2.45436e-05, 0.0, 0.0),
    4: (0.211817, -1.19943e-03, 1.30638e-04, -1.00731e-04, 1.45915e-05, 0.0, 0.0),
    8: (-98.7128, -4.24832e-02, 9.30378e-03, -6.74998e-04, 1.45564e-05, -1.59581e-06, -4.17424e-07),
    9: (-8.26094, -1.45182e-02, 2.19009e-03, 8.32903e-04, -1.30953e-04, 0.0, 0.0),
    10: (-1.0, 3.04593e-02, 3.42066e-03, -4.65711e-04, -1.30412e-05, 0.0, 0.0),
    11: (-13.3772, -2.46887e-03, 1.42101e-02, -1.82695e-03, 4.31924e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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

"""US9971127B2/embodiment-3: camera lens, 7 elements, 4.487 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.487 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.04397949, 1.749, (1.618, 49.82)),  # 1
    (9.12476488, 6.648, None),
    (-24.36336093, 1.974, (1.517, 64.2)),
    (8.886733083, 3.474, None),
    (53.4804248, 15.99, (2.001, 29.13)),  # 5
    (-15.92176181, -0.906, None),
    (0.0, 2.186, None),  # 7: stop
    (42.93756248, 6.318, (1.565, 58)),
    (-10.55595881, 0.05, None),
    (-15.84988616, 1.082, (2.003, 19.32)),  # 10
    (33.14881544, 2.052, None),
    (35.16946959, 7.296, (1.497, 81.61)),
    (-12.67666575, 0.05, None),
    (9.087321757, 9.435, (1.565, 58)),
    (14.60745978, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.309, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-48.10363, -1.541186e-04, -5.488822e-06, 1.022833e-07, -3.988831e-09),
    9: (0.3474113, -1.529356e-04, 3.184182e-06, -4.357874e-08, -1.020702e-10),
    14: (-2.246088, 2.592427e-04, -5.186554e-07, 7.376083e-09, 3.518355e-11),
    15: (-16.15053, 7.490079e-04, -2.241914e-05, 8.604405e-07, -8.058894e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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

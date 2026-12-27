"""US9823450B2/embodiment-2: miniature camera lens, 5 elements, 3.081 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.081 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.37605, 1.004, (1.716, 51.24)),  # 1
    (4.43983, 12.141, None),
    (6.20939, 1.509, (1.565, 58)),
    (-7.46235, 0.0, None),
    (0.0, 3.32, None),  # 5: stop
    (-6.13192, 0.752, (1.645, 21.64)),
    (4.52551, 0.053, None),
    (5.23462, 3.609, (1.565, 58)),
    (-3.63238, 0.348, None),
    (10.40814, 3.034, (1.565, 58)),  # 10
    (9.28675, 0.5, None),
    (0.0, 0.7, (1.517, 64.135)),
    (0.0, 0.737, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.498659, -3.21413e-04, -1.57743e-05, 1.6964e-06, -1.06465e-06),
    4: (-1.034971, 1.07302e-03, 3.25588e-05, -1.82132e-05, 8.87284e-07),
    6: (0.0, -6.80952e-03, -1.24342e-04, 1.89297e-05, -1.67146e-06),
    7: (0.0, -7.96667e-03, 1.3676e-04, -5.83443e-06, 2.52258e-07),
    8: (-0.097327, -3.57417e-03, -1.21502e-04, 2.06714e-05, -4.81015e-07),
    9: (-0.461395, -1.58346e-03, 5.01617e-04, -3.01339e-05, 1.28435e-06),
    10: (-5.337896, -3.37376e-03, 4.86363e-04, -1.84712e-05, 6.29051e-08),
    11: (1.874786, -1.96202e-03, -3.19655e-04, 7.01115e-05, -1.91e-06),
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

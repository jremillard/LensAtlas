"""US9823450B2/embodiment-3: camera lens, 5 elements, 2.783 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.783 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.81294743, 3.194, (1.578, 66.93)),  # 1
    (2.357341175, 4.574, None),
    (7.431075601, 0.676, (1.71, 51.81)),
    (-5.342353766, 0.0, None),
    (0.0, 1.923, None),  # 5: stop
    (-6.862068694, 0.509, (1.65, 21.4)),
    (4.264139563, 0.05, None),
    (4.853293566, 3.032, (1.564, 57.97)),
    (-2.600870126, 0.05, None),
    (16.65778524, 1.183, (1.54, 57.42)),  # 10
    (125.1914473, 0.5, None),
    (0.0, 0.7, (1.517, 64.13)),
    (0.0, 1.826, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.21471, -2.689883e-02, -1.111771e-03, 7.281742e-04, -1.663295e-04),
    7: (-0.06779154, -2.321512e-02, 2.420298e-03, -2.131987e-04, 1.782231e-06),
    8: (0.8697774, -9.447597e-03, 9.475541e-04, -5.360386e-05, 1.585235e-06),
    9: (-1.002601, -3.627734e-04, 3.998158e-05, -1.719e-06, 7.626333e-06),
    10: (9.746906, 1.622002e-04, 5.384724e-05, -9.622636e-06, -9.969486e-08),
    11: (1268.149, 7.239464e-04, -2.249023e-04, 2.705436e-05, 2.072634e-07),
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

"""US8879169B2/embodiment-8: miniature camera lens, 3 elements, 2 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.031, None),  # 1: stop
    (0.792, 0.65, (1.53, 55.8)),
    (57.077, 0.13, None),
    (-0.794, 0.206, (1.633, 23.4)),
    (-1.429, 0.03, None),  # 5
    (1.482, 0.65, (1.544, 55.9)),
    (1.172, 0.2, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.057, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.054, 2.9823e+00, -1.7791e+01, 7.9989e+01, -1.4659e+02, -7.8028e+01, 0.0),
    3: (50.0, 9.5165e-01, -1.2035e+01, 8.7453e+01, -5.0239e+02, 8.0294e+02, 0.0),
    4: (-0.29843, 3.973e+00, -2.4227e+01, 1.2119e+02, -4.5802e+02, 1.506e+02, 0.0),
    5: (0.83553, 9.5886e-01, 8.4915e+00, -4.2504e+01, 7.4247e+01, -3.7314e+01, 0.0),
    6: (-76.482, -6.8174e-01, 2.4067e+00, -3.4505e+00, 4.2085e-01, 4.8911e+00, -3.9323e+00),
    7: (-11.844, -2.6805e-01, 2.6534e-01, -1.7624e-01, -6.4001e-02, 1.3671e-01, -6.3735e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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

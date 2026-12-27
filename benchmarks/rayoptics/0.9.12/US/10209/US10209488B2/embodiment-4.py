"""US10209488B2/embodiment-4: wide-angle lens, 5 elements, 2.3 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.3 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.445, 0.25, (1.566, 37.4)),  # 1
    (-3.287, 0.833, None),
    (0.0, -0.025, None),  # 3: stop
    (3.13, 1.004, (1.544, 56)),
    (-1.48, 0.025, None),  # 5
    (2.122, 0.201, (1.669, 19.5)),
    (1.369, 0.467, None),
    (-2.999, 0.679, (1.53, 55.8)),
    (-0.937, 0.224, None),
    (-6.231, 0.722, (1.614, 26)),  # 10
    (1.248, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.052, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.95554, 3.0258e-01, -2.2681e-01, 1.7892e-01, -9.7051e-02, 3.1961e-02, -4.714e-03, 0.0),
    2: (6.8882, 3.807e-01, -2.3941e-01, 2.3931e-01, -9.5996e-02, 2.9523e-03, 2.0837e-02, 0.0),
    4: (-53.625, 2.0174e-01, -3.7618e-01, 2.7192e-01, 2.0646e-01, -6.8034e-01, 0.0, 0.0),
    5: (-1.2151, -2.2234e-03, -5.9492e-02, 2.5809e-01, -5.6239e-01, 2.6075e-01, 0.0, 0.0),
    6: (1.235, -2.9987e-01, 1.9272e-01, -5.7207e-02, -1.642e-01, 1.5999e-01, -8.7259e-02, 0.0),
    7: (-1.3935, -2.6206e-01, 2.5028e-01, -1.4913e-01, 3.3587e-02, -4.4357e-03, 1.2936e-03, 0.0),
    8: (1.5714, 7.4136e-02, -1.0237e-01, 2.5364e-01, -2.1783e-01, 5.1664e-02, 3.1432e-02, -1.6411e-02),
    9: (-1.337, 1.5328e-01, -4.5263e-01, 8.0324e-01, -7.793e-01, 4.5922e-01, -1.4644e-01, 1.8733e-02),
    10: (-23.626, -1.4488e-01, -2.073e-01, 5.2053e-01, -5.1161e-01, 2.5473e-01, -6.1721e-02, 5.7679e-03),
    11: (-5.614, -1.1556e-01, 6.7829e-02, -2.4727e-02, 5.4868e-03, -7.2955e-04, 5.2483e-05, -1.5492e-06),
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

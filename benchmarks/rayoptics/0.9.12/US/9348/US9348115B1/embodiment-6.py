"""US9348115B1/embodiment-6: wide-angle lens, 5 elements, 1.41 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.41 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0, 0.802, (1.724, 38.1)),  # 1
    (2.38, 2.081, None),
    (-5.724, 1.87, (1.614, 25.6)),
    (-2.683, 0.394, None),
    (0.0, 0.268, None),  # 5: stop
    (3.621, 0.997, (1.514, 56.8)),
    (-1.105, 0.211, None),
    (-0.465, 0.3, (1.614, 25.6)),
    (-2.286, 0.05, None),
    (1.24, 1.327, (1.535, 55.7)),  # 10
    (-1.717, 0.45, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.45, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.497, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (10.567, 2.2651e-03, -2.5048e-02, 1.3541e-02, -3.9657e-03, 6.7219e-04),
    4: (-3.3295, -4.2436e-02, 1.8644e-02, -5.8451e-03, 1.2813e-03, -2.3265e-04),
    6: (-3.8494, 6.2332e-03, -1.8864e-01, 3.6405e-01, -7.631e-01, 4.9351e-01),
    7: (-1.6701, -2.4884e-01, 7.6513e-02, 4.656e-01, -7.0168e-01, 3.0604e-01),
    8: (-2.4872, -7.7184e-01, 1.7599e+00, -1.934e+00, 1.18e+00, -2.913e-01),
    9: (-98.926, -1.0121e-01, 1.5697e-01, -1.3331e-01, 5.9745e-02, -1.1085e-02),
    10: (-6.9888, 2.194e-02, 4.5041e-02, -4.8926e-02, 2.0185e-02, -3.6557e-03),
    11: (-0.77728, 1.2315e-01, 8.0274e-02, -6.5354e-02, 1.5408e-02, -1.3339e-03),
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

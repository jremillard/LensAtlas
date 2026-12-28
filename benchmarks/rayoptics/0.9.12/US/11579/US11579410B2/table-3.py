"""US11579410B2/table-3: miniature camera lens, 3 elements, 3.988 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 500.0
STOP = 3
EPD = 3.988 / 2.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.0496, 0.6767, (1.511, 64.17)),  # 1
    (2.0244, 0.2902, None),
    (0.0, 0.03, None),  # 3: stop
    (1.8485, 0.2495, (1.528, 55.78)),
    (1.7923, 1.3024, None),  # 5
    (-1.6298, 0.25, (1.528, 55.78)),
    (-7.1273, 0.1802, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2415, -1.4997e-02, -1.94e-02, 1.4354e-01, -5.9301e-01, 1.2546e+00, -1.3337e+00, 5.5769e-01),
    2: (7.3756, 1.408e-01, -1.2529e-01, 2.1054e+00, -9.4535e+00, 2.3099e+01, -2.6522e+01, 1.0825e+01),
    4: (6.0584, 3.6686e-01, 1.0451e-01, 4.4684e-01, -3.1561e+00, 1.2979e+01, -2.0675e+01, 1.0034e+01),
    5: (7.9141, 3.5986e-01, 7.8044e-01, -5.3606e+00, 2.7148e+01, -5.5201e+01, 4.6383e+01, -1.3849e+01),
    6: (-8.232, -9.9174e-01, 2.8964e+00, -1.1036e+01, 2.9201e+01, -4.7668e+01, 4.3402e+01, -1.6145e+01),
    7: (-96.7887, -7.4645e-01, 1.9085e+00, -4.8299e+00, 8.0632e+00, -8.089e+00, 4.3698e+00, -9.3204e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

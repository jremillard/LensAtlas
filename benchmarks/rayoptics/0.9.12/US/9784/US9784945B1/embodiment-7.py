"""US9784945B1/embodiment-7: wide-angle lens, 4 elements, 1.58 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.58 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.511, 0.55, (1.537, 55.9)),  # 1
    (5.506, 0.948, None),
    (0.0, 0.103, None),  # 3: stop
    (2.352, 0.796, (1.537, 55.9)),
    (-1.052, 0.1, None),  # 5
    (-1.411, 0.25, (1.619, 23.3)),
    (-3.393, 0.1, None),
    (0.876, 0.306, (1.537, 55.9)),
    (1.129, 0.3, None),
    (0.0, 0.7, (1.51, 64.2)),  # 10
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 1.9632e-01, -9.4357e-02, 6.5137e-02, -4.3074e-02, 2.8272e-02, -9.2573e-03),
    2: (-19.992, 2.7969e-01, 5.4624e-01, -2.6041e+00, 5.5304e+00, -5.3632e+00, 1.8413e+00),
    4: (-74.928, 4.5468e-01, -4.1859e+00, 2.5038e+01, -1.239e+02, 3.0586e+02, -2.7197e+02),
    5: (0.24317, 1.0791e+00, -6.6209e+00, 1.1171e+01, 2.6644e+00, -3.0023e+01, 2.5053e+01),
    6: (0.099652, 2.645e+00, -1.2062e+01, 2.6499e+01, -3.5783e+01, 3.0144e+01, -1.1454e+01),
    7: (10.411, 1.1907e+00, -4.1044e+00, 6.9366e+00, -6.5758e+00, 3.6651e+00, -8.7593e-01),
    8: (-3.0275, -1.354e-01, -7.2669e-01, 1.4313e+00, -1.9692e+00, 1.556e+00, -5.1143e-01),
    9: (-0.43559, -9.5302e-02, -6.3134e-01, 9.1597e-01, -7.0986e-01, 2.8841e-01, -5.1069e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

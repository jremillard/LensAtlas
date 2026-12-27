"""US8422146B1/embodiment-3: miniature camera lens, 4 elements, 2.86 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.86 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.57105, 0.387, (1.544, 55.9)),  # 1
    (-76.9231, 0.027, None),
    (0.0, 0.301, None),  # 3: stop
    (-4.9943, 0.24, (1.632, 23.4)),
    (39.2157, 0.24, None),  # 5
    (-2.20507, 0.859, (1.53, 55.8)),
    (-0.64896, 0.248, None),
    (-83.3333, 0.27, (1.544, 55.9)),
    (0.84794, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-13.0111, 4.06171e-01, -9.61192e-01, 1.87849e+00, -3.02284e+00, 1.71184e+00, -3.88037e-01),
    2: (-30.0, -6.3165e-02, -4.98515e-02, -9.39096e-01, 3.21591e+00, -1.1207e+01, 1.82626e+01),
    4: (-0.00000000000000746425, -3.87128e-02, 7.44394e-01, -9.93265e+00, 4.16017e+01, -8.85109e+01, 7.68544e+01),
    5: (-30.0, 2.37494e-01, -6.28758e-01, 2.20204e+00, -7.6604e+00, 1.3242e+01, -8.59526e+00),
    6: (5.48566, 1.1457e-01, 3.5443e-01, -1.36892e+00, 5.18103e+00, -7.99428e+00, 4.60431e+00),
    7: (-3.94928, -5.36868e-01, 1.01953e+00, -1.46947e+00, 1.27559e+00, -3.10984e-01, -6.08606e-02),
    8: (-30.0, -1.6928e-01, 4.30468e-02, 3.94513e-02, -2.55923e-02, 5.79002e-03, -4.88565e-04),
    9: (-7.4334, -1.75538e-01, 9.02301e-02, -3.75086e-02, 9.15496e-03, -1.12141e-03, 4.50692e-05),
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

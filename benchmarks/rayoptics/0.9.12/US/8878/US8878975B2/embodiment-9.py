"""US8878975B2/embodiment-9: miniature camera lens, 4 elements, 1.85 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.85 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.085, None),  # 1: stop
    (0.74571, 0.367, (1.544, 55.9)),
    (2.0974, 0.102, None),
    (28.5714, 0.23, (1.64, 23.3)),
    (2.76459, 0.105, None),  # 5
    (-3.0821, 0.391, (1.544, 55.9)),
    (-0.43266, 0.03, None),
    (14.8148, 0.241, (1.544, 55.9)),
    (0.45674, 0.3, None),
    (0.0, 0.15, (1.517, 64.2)),  # 10
    (0.0, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.462928, 6.96321e-02, -3.66977e-01, 4.90285e+00, -3.30507e+01, 0.0, 0.0, 0.0),
    3: (-1.50562, -1.10927e+00, -2.97696e+00, -1.32052e+01, 4.13444e+01, 0.0, 0.0, 0.0),
    4: (-1.0, -2.09065e+00, -4.03232e+00, -2.70633e+01, 4.03291e+02, -8.82246e+02, 0.0, 0.0),
    5: (-8.45028, -4.80904e-01, -3.23076e+00, 7.94006e+00, 4.6777e+01, 0.0, 0.0, 0.0),
    6: (-4.07248, 1.33094e+00, -5.52155e+00, 3.67291e+01, -3.39866e+02, 1.60354e+03, -3.80036e+03, 3.50937e+03),
    7: (-4.35399, -4.5476e-02, 1.84934e+00, 1.0739e+01, -4.61926e+01, -1.17408e+01, 2.09763e+02, -2.10895e+02),
    8: (-1.0, -1.05472e+00, 2.34431e+00, -3.91115e+00, 6.69501e+00, -6.97987e+00, 4.18551e+00, -1.68989e+00),
    9: (-7.08107, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

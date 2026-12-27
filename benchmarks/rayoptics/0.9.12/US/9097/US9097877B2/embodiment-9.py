"""US9097877B2/embodiment-9: miniature camera lens, 5 elements, 2.86 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.86 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.797, 0.279, (1.634, 23.8)),  # 1
    (8.828, 0.064, None),
    (0.0, 0.001, None),  # 3: stop
    (2.236, 0.469, (1.544, 55.9)),
    (-5.043, 0.256, None),  # 5
    (-1.974, 0.412, (1.544, 55.9)),
    (-1.247, 0.121, None),
    (-1.254, 0.456, (1.65, 21.4)),
    (75.951, 0.367, None),
    (0.818, 0.8, (1.583, 30.2)),  # 10
    (1.065, 0.7, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-42.484, -3.6993e-02, 1.1049e-01, 2.9489e-01, -8.2487e-01, 6.2074e-01, 1.5195e+00, -1.7965e+00),
    2: (1.0, -2.9204e-01, 1.0947e+00, -8.1292e-01, -1.6758e+00, 6.7151e+00, -1.461e+00, 6.5913e-01),
    4: (-3.1268, -4.9799e-01, 2.9408e+00, -2.689e+01, 1.6618e+02, -5.9514e+02, 1.1133e+03, -8.4755e+02),
    5: (28.455, -3.9926e-01, -4.0346e-01, 2.2541e+00, -1.3359e+01, 3.9591e+01, -5.6452e+01, 3.0476e+01),
    6: (1.9094, -2.2117e-01, -2.0378e+00, 1.1818e+01, -4.4754e+01, 9.249e+01, -9.0263e+01, 3.4039e+01),
    7: (-0.0094868, -2.5635e-01, -3.241e+00, 1.7227e+01, -4.2012e+01, 5.7468e+01, -4.1872e+01, 1.2954e+01),
    8: (-16.874, -1.9546e+00, 2.5408e+00, -1.5949e+00, 5.0564e+00, -1.0368e+01, 8.1175e+00, -2.104e+00),
    9: (-50.0, -1.387e+00, 3.0348e+00, -5.1662e+00, 6.0577e+00, -4.0493e+00, 1.3923e+00, -1.9241e-01),
    10: (-3.7871, -2.4867e-01, 8.1946e-02, 1.3728e-02, -4.3614e-02, 3.2424e-02, -1.0774e-02, 1.3167e-03),
    11: (-2.1991, -2.0688e-01, 1.1315e-01, -4.2246e-02, 8.4177e-03, -4.3197e-04, -1.0659e-04, 1.2414e-05),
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

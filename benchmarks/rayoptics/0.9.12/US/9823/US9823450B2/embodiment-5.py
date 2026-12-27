"""US9823450B2/embodiment-5: miniature camera lens, 5 elements, 3.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (201.3888963, 0.948, (1.668, 56.44)),  # 1
    (4.60712987, 11.819, None),
    (3.333268522, 1.557, (1.516, 56.86)),
    (-12.97874943, 0.0, None),
    (0.0, 2.463, None),  # 5: stop
    (-2.328799963, 0.327, (1.647, 21.54)),
    (19.01199045, 0.143, None),
    (9.455432179, 2.238, (1.541, 57.47)),
    (-3.044998784, 1.08, None),
    (7.376771778, 1.225, (1.565, 58)),  # 10
    (9.905486953, 0.8, None),
    (0.0, 0.7, (1.517, 64.13)),
    (0.0, 1.933, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.4060131, 9.955483e-04, -9.485329e-05, 3.996271e-05, -2.18953e-05),
    4: (-29.64654, -6.713839e-04, 7.478044e-05, -1.764698e-04, 1.477251e-05),
    6: (-0.1120562, -6.539781e-03, -3.334534e-03, 6.727982e-04, -3.714864e-05),
    7: (28.36832, 1.214086e-03, -3.172889e-03, 7.024884e-04, -5.181799e-05),
    8: (1.769433, 1.356116e-03, -1.342179e-03, 2.161258e-04, -1.332486e-05),
    9: (-0.7118802, -1.964251e-04, 2.867643e-05, 6.295893e-05, -5.098695e-06),
    10: (0.5107316, 3.268539e-04, -3.891963e-05, 6.692745e-06, -3.912496e-07),
    11: (-2.221575, 1.126932e-04, -1.922253e-04, 2.029815e-05, -9.102845e-07),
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

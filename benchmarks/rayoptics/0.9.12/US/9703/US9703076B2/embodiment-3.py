"""US9703076B2/embodiment-3: camera lens, 5 elements, 1.888 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.888 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.91929, 8.0, (1.6935, 53.2008)),  # 1
    (8.93712, 4.534054, None),
    (-10.9314, 2.589981, (1.565, 58)),
    (4.1986, 1.90945, None),
    (8.94698, 15.09451, (1.65, 21.4)),  # 5
    (6.88751, 0.201138, None),
    (0.0, 0.05, None),  # 7: stop
    (5.44657, 0.862168, (1.516798, 64.1983)),
    (-8.20618, 0.05, None),
    (5.40478, 7.623778, (1.565, 58)),  # 10
    (-16.3661, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.681977, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-33.842328, 1.43925e-04, -2.85464e-07, -6.9303e-08, -8.85926e-10, 4.42588e-11, -3.43828e-13),
    4: (-0.315478, 1.1474e-03, -5.72737e-07, 3.0567e-06, -3.27619e-08, -1.1052e-08, -1.0768e-10),
    5: (-10.519855, 1.1288e-03, 3.59028e-05, -1.51872e-07, -3.89178e-07, 4.04119e-08, -1.25684e-09),
    6: (-3.827857, 1.87353e-03, -2.66821e-04, 1.3031e-04, -2.79158e-05, 3.59518e-07, -3.11858e-10),
    10: (-6.429362, 4.28284e-03, -4.51504e-04, 4.19721e-05, -4.57813e-06, 2.9148e-08, -6.4868e-10),
    11: (-33.686156, 5.2407e-03, 8.96886e-05, 2.69984e-05, 3.20948e-06, -3.29288e-09, 1.51926e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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

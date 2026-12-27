"""US12541079B2/embodiment-3: miniature camera lens, 3 elements, 1.11 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.11 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.072, None),  # 1: stop
    (0.844, 0.347, (1.73, 35)),
    (-9.2959, 0.001, None),
    (0.0, 0.285, None),
    (-0.3006, 0.175, (1.731, 27.5)),  # 5
    (-0.3006, 0.03, None),
    (-12.8775, 0.404, (1.731, 27.5)),
    (2.3203, 0.09, None),
    (0.0, 0.15, (1.508, 64.2)),
    (0.0, 0.19, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-2.03321, -1.4392069e-01, 6.2617572e+00, -1.5870876e+02, 1.4347317e+03, -6.7700639e+03, 1.1614282e+04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (88.4558, -9.0227566e-01, -1.2207659e+01, 2.4675306e+02, -3.5460662e+03, 2.8500729e+04, -1.1868191e+05, 1.9966363e+05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.13341, 2.0121702e+00, 7.5644345e+01, -1.8614517e+03, 3.3824066e+04, -4.0546961e+05, 3.0656312e+06, -1.4119786e+07, 3.6143596e+07, -3.9168557e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-6.7939, -5.642106e+00, 1.0391739e+02, -1.2284406e+03, 1.8136281e+04, -2.166361e+05, 1.7466114e+06, -8.7410068e+06, 2.4443506e+07, -2.9108666e+07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (31.0734, 1.8633041e+01, -6.6698217e+02, 1.7580183e+04, -3.3870532e+05, 4.7330303e+06, -4.8150367e+07, 3.5837464e+08, -1.9542204e+09, 7.7694464e+09, -2.2204465e+10, 4.4336418e+10, -5.861865e+10, 4.6052705e+10, -1.6260163e+10),
    8: (1.3557, -1.9249635e+00, 1.8697957e+01, -2.5493667e+02, 2.8080557e+03, -2.352078e+04, 1.4136009e+05, -5.9306241e+05, 1.7046691e+06, -3.273468e+06, 4.0032306e+06, -2.81465e+06, 8.6495814e+05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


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

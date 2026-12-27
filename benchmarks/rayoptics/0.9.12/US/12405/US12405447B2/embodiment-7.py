"""US12405447B2/embodiment-7: wide-angle lens, 8 elements, 2.33 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.33 / 1.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.515, 0.8, (1.734, 51.5)),  # 1
    (3.3608, 3.759, None),
    (-4.3171, 1.466, (1.544, 56)),
    (-12.6758, 1.861, None),
    (0.0, 0.056, None),  # 5: stop
    (13.3969, 1.021, (1.589, 61.1)),
    (-7.3443, 0.615, None),
    (14.3929, 1.076, (1.534, 56)),
    (-7.5051, 0.119, None),
    (0.0, -0.019, None),  # 10
    (5.3638, 1.762, (1.734, 51.5)),
    (-5.7679, 0.005, (1.55, 43.9)),
    (-5.7679, 0.6, (1.922, 20.9)),
    (27.6149, 0.487, None),
    (-28.9213, 0.36, (1.686, 18.4)),  # 15
    (14.9801, 1.5, None),
    (0.0, 0.7, (1.516, 64.1)),
    (0.0, 0.827, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.111332, 1.3541242e-02, -6.0590696e-04, -7.2486615e-05, 2.4948929e-05, -3.2565941e-06, 1.9449177e-07, -3.7074481e-09, 0.0, 0.0),
    4: (33.0833, 2.0516852e-02, 2.1415822e-04, 4.0121107e-04, -4.1541338e-04, 2.2184576e-04, -5.1448809e-05, 4.6529513e-06, 0.0, 0.0),
    8: (-53.7767, 7.1703393e-03, 9.8658087e-04, -1.1835713e-03, 8.9950164e-04, -4.1071311e-04, 1.0958956e-04, -1.5817503e-05, 9.4940735e-07, 0.0),
    9: (9.02818, 4.3252912e-03, 9.5882626e-04, -3.606242e-04, 3.153365e-04, -1.5538857e-04, 4.4700011e-05, -6.8289556e-06, 4.3323005e-07, 0.0),
    15: (90.0, -1.9221546e-02, 7.6570636e-03, -7.0815953e-03, 4.623931e-03, -1.9883666e-03, 5.2678944e-04, -8.2501482e-05, 6.8085197e-06, -2.1994732e-07),
    16: (0.703796, -8.6415383e-03, 6.7284781e-03, -5.2350346e-03, 3.2743737e-03, -1.3748873e-03, 3.6496647e-04, -5.9218245e-05, 5.3704376e-06, -2.0871695e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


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

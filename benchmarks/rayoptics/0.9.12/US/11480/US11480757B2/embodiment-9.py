"""US11480757B2/embodiment-9: telephoto lens, 3 elements, 28.24 mm, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.24 / 3.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.79, 1.674, (1.582, 30.2)),  # 1
    (55.164, 0.04, None),
    (4.574, 0.64, (1.679, 18.4)),
    (2.723, 1.481, None),
    (-202.84, 0.972, (1.614, 26)),  # 5
    (-15.151, 0.03, None),
    (0.0, 5.03, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.11, (1.517, 64.2)),  # 10
    (0.0, 9.611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.38628, 2.6679e-06, -5.505e-04, 1.217e-04, -1.1692e-05, 6.439e-07, -1.9819e-08, 2.6713e-10),
    2: (99.0, -9.317e-03, 2.7396e-03, -3.6409e-04, 2.9968e-05, -1.4241e-06, 3.0609e-08, -1.3574e-10),
    3: (-1.5599, -1.4542e-02, 4.3163e-03, -6.7762e-04, 5.2077e-05, -1.5622e-06, -2.5489e-08, 1.8544e-09),
    4: (-0.76745, -8.2576e-03, 2.8643e-03, -7.8998e-04, 9.634e-05, -5.7642e-06, 1.2917e-07, 5.0613e-10),
    5: (-99.0, 2.2779e-03, 2.3789e-04, -2.1469e-04, 4.8942e-05, -5.9143e-06, 3.5384e-07, -7.9962e-09),
    6: (17.44, 1.4425e-03, -1.4489e-04, -4.5368e-05, 1.7958e-05, -2.4134e-06, 1.4296e-07, -2.6043e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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

"""US12481131B2/embodiment-7: wide-angle lens, 8 elements, 4.18 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.18 / 1.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-26.59, 1.25, (1.545, 56.1)),  # 1
    (4.38, 3.032, None),
    (10.45, 1.865, (1.74, 28.3)),
    (-71.51, 2.537, None),
    (-5.76, 1.762, (1.959, 17.5)),  # 5
    (-7.33, -0.435, None),
    (0.0, 0.808, None),  # 7: stop
    (9.44, 3.254, (1.697, 56.2)),
    (-4.96, 0.005, (1.55, 43.9)),
    (-4.96, 0.6, (1.717, 29.5)),  # 10
    (17.76, 0.1, None),
    (6.73, 2.729, (1.804, 46.6)),
    (-66.96, 1.058, None),
    (14.87, 1.295, (1.923, 20.9)),
    (-20.03, 0.05, None),  # 15
    (-51.4, 0.7, (1.959, 17.5)),
    (9.0, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.895, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.6579893e-05, 4.8079623e-06, -2.2987559e-07, 5.2893637e-09, -4.4306421e-11, -4.7035593e-14, 3.5754942e-17),
    2: (-0.335083, -1.2340104e-04, -4.2933174e-05, 5.4856457e-06, -5.0683818e-07, 2.0231971e-08, -3.3725928e-10, 0.0),
    14: (-42.0659, -6.6919615e-04, -1.3629537e-04, -1.0333931e-05, 2.6182418e-06, -9.6254149e-08, 0.0, 0.0),
    15: (26.8896, 6.5145916e-04, -8.1504644e-05, 1.112628e-05, 3.0293996e-07, 1.452533e-08, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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

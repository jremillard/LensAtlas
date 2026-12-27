"""US12210139B2/embodiment-5: wide-angle lens, 10 elements, 6.26 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.26 / 1.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (250.0, 0.933, (1.806, 40.7)),  # 1
    (6.1539, 2.06, None),
    (89.0586, 2.021, (2.001, 25.4)),
    (-9.788, -0.319, None),
    (0.0, 0.61, None),  # 5: stop
    (-7.2315, 2.083, (1.749, 35)),
    (12.458, 0.005, (1.514, 38.8)),
    (12.458, 4.77, (1.613, 58.6)),
    (-7.2968, 0.1, None),
    (32.9179, 2.908, (1.729, 54.7)),  # 10
    (-15.9672, -1.054, None),
    (0.0, 1.154, None),
    (14.9149, 4.697, (1.729, 54.7)),
    (-9.7571, 0.005, (1.514, 38.8)),
    (-9.7571, 0.8, (2.001, 25.4)),  # 15
    (10.2765, 1.294, None),
    (10.8936, 5.07, (1.772, 49.6)),
    (36.2421, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.963, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-99.0, 2.54279e-03, -1.75851e-04, 7.954e-06, -1.81525e-07, 1.39344e-09),
    2: (-0.893978, 4.3388e-03, -5.37005e-05, -7.5059e-06, 1.71748e-06, -4.93481e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10, 7: 13, 9: 15, 10: 17}  # number: front surface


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

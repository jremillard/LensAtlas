"""US10437017B2/embodiment-6: miniature camera lens, 5 elements, 5.12 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.12 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.392, None),  # 1: stop
    (1.4, 0.768, (1.544, 55.9)),
    (-134.354, 0.079, None),
    (-42.958, 0.23, (1.614, 26)),
    (2.789, 0.417, None),  # 5
    (-5.456, 0.44, (1.671, 19.5)),
    (-6.173, 0.73, None),
    (2.814, 0.45, (1.511, 56.8)),
    (1.916, 0.423, None),
    (9.382, 0.81, (1.614, 26)),  # 10
    (6.121, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.27646, 1.5721e-02, 1.5042e-02, -5.5501e-03, 1.4527e-02, -2.1328e-03, 0.0, 0.0),
    3: (-99.0, 5.8999e-03, 1.1502e-01, -1.4808e-01, 1.3306e-01, -1.0092e-01, 0.0, 0.0),
    4: (-90.014, -3.9641e-02, 3.0801e-01, -4.7782e-01, 4.2875e-01, -2.3855e-01, 0.0, 0.0),
    5: (-9.851, 2.8832e-03, 3.9615e-01, -1.0076e+00, 2.0395e+00, -2.1965e+00, 1.006e+00, 0.0),
    6: (-47.37, -2.0451e-01, 1.8247e-01, -2.302e-01, 5.1184e-01, -4.7872e-01, 1.4821e-01, 0.0),
    7: (13.885, -1.4213e-01, 2.1966e-01, -2.9683e-01, 4.1033e-01, -2.5631e-01, 5.9349e-02, 0.0),
    8: (0.12999, -2.7016e-01, 1.1158e-01, -8.9483e-02, 6.7144e-02, -2.5716e-02, 4.862e-03, -3.7212e-04),
    9: (-9.4883, -1.1916e-01, 1.2467e-02, 6.0514e-03, -4.8221e-03, 2.2228e-03, -5.647e-04, 5.4197e-05),
    10: (9.4037, -1.0175e-01, 4.5359e-02, -1.3479e-02, 2.445e-03, -1.9832e-04, -9.5219e-06, 2.1277e-06),
    11: (-38.168, -6.5114e-02, 1.5908e-02, 2.9121e-03, -2.8334e-03, 7.0925e-04, -8.0659e-05, 3.5889e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

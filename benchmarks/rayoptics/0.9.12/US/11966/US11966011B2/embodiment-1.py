"""US11966011B2/embodiment-1: wide-angle lens, 2 elements, 0.42 mm, f/2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 20.0
STOP = 3
EPD = 0.42 / 2.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.7596, 0.8956, (1.54, 56.1)),  # 1
    (-1.8631, 0.4342, None),
    (0.0, -0.0085, None),  # 3: stop
    (0.5477, 0.2272, (1.64, 23.5)),
    (-0.965, 0.3651, None),  # 5
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.0682, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.5108, 7.4497e-01, -1.299e+00, 1.562e+00, -1.1998e+00, 5.4915e-01, -1.1617e-01, 0.0, 0.0, 0.0),
    2: (5.5467, 4.4004e+00, -3.2641e+00, 6.0072e+01, -1.0272e+03, 1.2218e+04, -2.0684e+04, 0.0, 0.0, 0.0),
    4: (-3.6869, 2.0273e+00, 2.9497e+02, -4.6285e+03, -1.8928e+05, -7.9391e+05, 9.6812e+06, -4.9938e+07, 0.0, 0.0),
    5: (-22.2296, 4.1399e+00, 6.7409e+01, -3.8585e+03, 1.2885e+05, -3.7817e+05, 8.4012e+06, -6.4516e+08, -1.9225e+10, -1.1208e+09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

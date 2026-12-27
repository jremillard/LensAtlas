"""US12541080B2/embodiment-9: camera lens, 4 elements, 12.26 mm, f/3.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 12.26 / 3.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.459, None),  # 1: stop
    (4.0496, 1.729, (1.545, 56.1)),
    (30.3592, 1.042, None),
    (-2.8902, 1.133, (1.66, 20.4)),
    (-99.046, 0.199, None),  # 5
    (1.9693, 0.485, (1.669, 19.5)),
    (2.3322, 0.426, None),
    (0.0, -0.152, None),
    (3.7932, 0.988, (1.587, 28.3)),
    (8.3147, 6.411, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.021, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.684354, 1.2487347e-03, -2.0433807e-04, 6.5887631e-05, -1.7708486e-05, 1.7573912e-06, -9.4204518e-08, 0.0),
    3: (-4.99986, 5.7085665e-03, -2.0171099e-03, 1.1529652e-03, -5.2318239e-04, 1.4432597e-04, -2.261737e-05, 1.5199613e-06),
    4: (-14.5672, -4.9020065e-03, 1.3606891e-02, -8.7525314e-03, 3.5191197e-03, -8.7617612e-04, 1.2205678e-04, -7.1962682e-06),
    5: (-99.0, -1.6176068e-02, 1.8464152e-02, -9.0700798e-03, 2.5858182e-03, -4.0674408e-04, 2.6461763e-05, 2.2474131e-07),
    6: (-6.24954, -1.4689728e-03, -1.4041519e-02, 1.2461106e-02, -6.263827e-03, 1.7576044e-03, -2.5984746e-04, 1.5967365e-05),
    7: (-7.2602, -7.098344e-03, -8.5438993e-03, 8.2667129e-03, -3.9601389e-03, 1.00837e-03, -1.2639044e-04, 6.4033066e-06),
    9: (1.44123, -3.9928258e-02, 1.1411205e-02, -6.4055184e-03, 2.5279501e-03, -7.088132e-04, 1.1701387e-04, -8.0406275e-06),
    10: (0.491521, -9.521004e-03, 8.1192313e-04, -1.1012309e-03, 4.5446288e-04, -1.0881458e-04, 1.4410038e-05, -8.2315242e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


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

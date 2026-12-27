"""US12782688B2/embodiment-9: wide-angle lens, 9 elements, 5.86 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.86 / 1.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (626.6294, 0.95, (1.497, 81.6)),  # 1
    (4.9229, 2.035, None),
    (-17.539, 1.386, (1.697, 16.3)),
    (-44.7157, 0.616, None),
    (0.0, 1.123, None),  # 5: stop
    (-21.2007, 0.95, (1.805, 25.5)),
    (-17.9661, 0.989, None),
    (-596.2368, 2.023, (1.804, 46.6)),
    (-9.434, -1.301, None),
    (0.0, 3.016, None),  # 10
    (51.5607, 2.2, (1.697, 55.5)),
    (-15.7383, 0.768, None),
    (22.5987, 4.349, (1.544, 56)),
    (-6.4307, 0.03, (1.485, 53.2)),
    (-6.4307, 1.233, (1.697, 16.3)),  # 15
    (72.9371, 2.288, None),
    (7.0747, 1.5, (1.656, 21.3)),
    (7.7623, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.937, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (24.6982, 7.373e-04, 2.556e-04, -8.671e-05, 1.661e-05, -1.689e-06, 8.538e-08, -1.551e-09),
    4: (-90.0, 8.338e-04, 3.646e-04, -1.444e-04, 2.944e-05, -3.041e-06, 1.388e-07, -2.13e-09),
    13: (13.0766, -1.481e-06, 1.278e-05, -8.522e-07, 2.512e-08, -3.796e-10, 0.0, 0.0),
    14: (0.18726, 2.508e-03, -2.495e-04, 1.944e-05, -7.235e-07, 1.322e-08, -8.994e-11, 0.0),
    15: (0.18726, 2.508e-03, -2.495e-04, 1.944e-05, -7.235e-07, 1.322e-08, -8.994e-11, 0.0),
    16: (90.0, -5.768e-05, 1.525e-05, 3.581e-07, 3.538e-08, -1.411e-09, 7.546e-12, 0.0),
    17: (-5.30327, -1.502e-03, -4.002e-05, 1.138e-06, 8.153e-08, -9.791e-10, -5.542e-11, 4.498e-13),
    18: (-5.71414, -1.542e-03, -4.468e-05, 3.12e-06, -1.729e-08, -1.958e-09, 6.936e-11, -1.23e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 8: 15, 9: 17}  # number: front surface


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

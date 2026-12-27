"""US8570667B2/table-19: miniature camera lens, 3 elements, 3.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.9 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.18, None),  # 1: stop
    (-23.5705, 1.054, (1.535, 56.3)),
    (-1.41279, 0.799, None),
    (-0.51122, 0.358, (1.634, 23.8)),
    (-0.9219, 0.297, None),  # 5
    (2.69491, 0.878, (1.535, 56.3)),
    (-7.4133, 1.3, None),
    (0.0, 0.6, (1.517, 64.2)),
    (0.0, 1.082, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.89563e-02, -6.86485e-02, 1.70711e-02, 1.19154e-02, -1.82185e-01, 1.14336e-01, 2.27494e-04),
    3: (-0.509043, -4.54989e-02, -9.16921e-03, -6.81678e-03, 1.33255e-02, -7.60595e-03, 8.94361e-04, 0.0),
    4: (-1.59522, 7.08526e-03, 5.7029e-02, -7.07734e-03, 2.20059e-03, -1.30507e-03, 6.48371e-05, 0.0),
    5: (-2.76113, -9.22264e-03, 2.58584e-02, -4.60328e-03, -1.11016e-03, 2.62634e-04, 1.34004e-04, 0.0),
    6: (-8.54483, -8.30574e-03, 4.59439e-03, -1.67776e-03, 7.37078e-05, -4.45318e-06, -2.43998e-06, 0.0),
    7: (-1.0, 2.64027e-02, -1.03159e-03, -5.67072e-04, -1.54102e-04, 4.01086e-05, -2.36138e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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

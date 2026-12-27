"""US10578838B2/embodiment-11: miniature camera lens, 5 elements, 5.14 mm, f/2.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.14 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.413, None),  # 1: stop
    (1.348, 0.695, (1.545, 56)),
    (17.281, 0.171, None),
    (-4.503, 0.228, (1.66, 20.4)),
    (3.457, 0.165, None),  # 5
    (5.1, 0.483, (1.66, 20.4)),
    (-6.259, 0.175, None),
    (-1.887, 0.251, (1.614, 26)),
    (-2.544, 1.294, None),
    (-10.41, 0.449, (1.544, 56)),  # 10
    (3.948, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.567, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14505, 1.0531e-02, 3.4699e-03, 4.3779e-02, -6.2851e-02, 4.9011e-02, 0.0, 0.0),
    3: (90.0, -7.4476e-02, 2.5938e-01, -4.6718e-01, 5.8377e-01, -3.2582e-01, 0.0, 0.0),
    4: (21.517, -1.9175e-01, 1.411e+00, -3.6509e+00, 5.9173e+00, -5.411e+00, 2.0293e+00, 0.0),
    5: (14.143, -3.6149e-01, 1.5923e+00, -3.5843e+00, 5.0637e+00, -3.662e+00, 7.6755e-01, 0.0),
    6: (-99.0, -2.3407e-01, 1.722e-01, 2.7106e-01, -1.9611e+00, 3.9617e+00, -2.6767e+00, 0.0),
    7: (20.334, -2.787e-01, 1.8957e-01, -6.3963e-01, 1.1021e+00, -6.3494e-01, -4.1942e-02, 0.0),
    8: (-2.7387, -1.1548e-01, 2.085e-01, -2.0182e-03, -1.6619e+00, 4.2293e+00, -4.3391e+00, 1.5403e+00),
    9: (-19.514, -3.7689e-02, 4.2309e-01, -5.7336e-01, 4.0938e-01, -2.0227e-01, 6.8041e-02, -1.0842e-02),
    10: (15.624, -1.5733e-01, 1.2311e-01, -6.4763e-02, 2.2045e-02, -4.3643e-03, 4.5806e-04, -1.9696e-05),
    11: (-40.413, -1.0658e-01, 5.9639e-02, -2.6152e-02, 7.2317e-03, -1.2443e-03, 1.1948e-04, -4.6518e-06),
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

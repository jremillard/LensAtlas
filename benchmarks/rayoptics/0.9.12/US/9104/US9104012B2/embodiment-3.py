"""US9104012B2/embodiment-3: miniature camera lens, 4 elements, 2.87 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.87 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.102, None),  # 1: stop
    (1.542, 0.597, (1.544, 55.9)),
    (-31.948, 0.162, None),
    (-5.814, 0.477, (1.64, 23.3)),
    (8.565, 0.349, None),  # 5
    (-2.051, 0.464, (1.544, 55.9)),
    (-0.752, 0.172, None),
    (3.75, 0.475, (1.544, 55.9)),
    (0.821, 0.57, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.74246, 5.8551e-03, -1.3338e-01, 3.401e-01, -6.6522e-01, 0.0, 0.0, 0.0),
    3: (-90.0, -1.7881e-01, -3.5464e-01, 4.1631e-01, -3.6035e-01, 0.0, 0.0, 0.0),
    4: (-49.651, -2.4765e-01, -2.9522e-01, 1.8002e-01, 7.9028e-01, -5.9526e-01, 0.0, 0.0),
    5: (75.09, 1.6231e-02, -1.7114e-01, 1.4967e-01, 2.0543e-03, -2.5445e-03, 0.0, 0.0),
    6: (2.8103, 1.2559e-01, 4.8169e-01, -2.7678e+00, 6.6159e+00, -8.6886e+00, 6.2097e+00, -1.8547e+00),
    7: (-2.6297, -2.8009e-02, -3.7695e-01, 1.4288e+00, -3.0614e+00, 3.6001e+00, -1.9538e+00, 3.7892e-01),
    8: (2.7343, -1.7698e-01, -3.8755e-02, 1.345e-01, -7.9556e-02, 2.1501e-02, -2.7049e-03, 1.1425e-04),
    9: (-5.1033, -1.2822e-01, 6.2314e-02, -2.1847e-02, 4.1612e-03, -6.6238e-05, -1.1771e-04, 1.3954e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

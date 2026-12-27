"""US8314999B1/embodiment-3: miniature camera lens, 4 elements, 3.59 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.59 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.36835, 0.549, (1.544, 55.9)),
    (-17.1803, 0.08, None),
    (-9.7581, 0.514, (1.632, 23.4)),
    (4.3547, 0.64, None),  # 5
    (7.0047, 0.487, (1.544, 55.9)),
    (1.87974, 0.082, None),
    (1.12073, 0.56, (1.53, 55.8)),
    (1.428, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.02402, 1.5918e-01, -1.29385e-01, -2.35353e-02, -2.13097e-01, 3.90989e-01, -6.08964e-01, -6.99564e-02),
    3: (0.0, -2.31984e-01, 9.89207e-02, -1.32848e-01, -8.84563e-02, 2.11291e-01, -9.79602e-02, -2.67652e-01),
    4: (-1.0, -1.71533e-01, 2.42954e-01, -1.33253e-01, 2.18534e-01, 1.19355e-01, -6.17068e-01, 4.54393e-01),
    5: (8.24037, 2.6503e-02, 6.83121e-02, 2.948e-01, -2.19351e-01, -4.78182e-01, 1.38108e+00, -8.51631e-01),
    6: (-1.0, 6.01072e-02, -4.32251e-01, 5.03268e-01, -3.51043e-01, 1.04182e-01, -2.60374e-02, 0.0),
    7: (-9.09827, -8.6311e-02, 5.30131e-02, -4.97296e-02, 1.94631e-02, -4.55048e-03, 4.87214e-04, 0.0),
    8: (-0.622342, -6.11125e-01, 5.16194e-01, -3.42037e-01, 1.22729e-01, -2.10981e-02, 1.2474e-03, 0.0),
    9: (-0.849467, -3.5602e-01, 2.23321e-01, -1.09078e-01, 2.93051e-02, -4.04454e-03, 2.44798e-04, 0.0),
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

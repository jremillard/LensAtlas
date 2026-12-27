"""US8432622B2/embodiment-6: wide-angle lens, 4 elements, 1.9 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.9 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-9.507, 1.576, (1.569, 56.1)),  # 1
    (3.4113, 1.251, None),
    (0.0, 0.15, None),  # 3: stop
    (-100.0, 1.543, (1.535, 56.3)),
    (-0.73855, 0.167, None),  # 5
    (-6.018, 0.5, (1.614, 25.6)),
    (1.01152, 0.212, None),
    (3.5594, 1.564, (1.535, 56.3)),
    (-1.7629, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.705, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 3.5304e-02, -5.049e-03, 4.97684e-04, -2.16129e-05, 3.22288e-07),
    2: (-2.70689, 4.51212e-02, 2.26284e-01, -3.02986e-01, 1.88768e-01, -4.07429e-02),
    4: (-16.8162, -1.07372e-01, 6.47664e-02, -3.77138e-01, 4.37744e-01, 0.0),
    5: (-2.82234, -1.64736e-01, 5.40315e-02, -4.38622e-02, 1.00789e-02, 0.0),
    6: (16.2671, -6.26836e-02, 1.56306e-02, 2.88303e-03, 2.7428e-04, 6.66526e-04),
    7: (-6.71404, -2.81189e-02, 9.48768e-03, -2.45078e-03, -2.5292e-04, 5.01832e-05),
    8: (-12.1394, 3.85886e-02, -1.15614e-02, 3.25562e-04, 8.33952e-04, -1.72403e-04),
    9: (-0.534052, 2.99113e-02, -5.42306e-04, 2.66125e-03, -2.99724e-04, -3.87898e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

"""US9684150B2/embodiment-5: miniature camera lens, 5 elements, 2.208 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.208 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.052, None),  # 1: stop
    (3.115213466, 0.478, (1.544, 55.53)),
    (-2.816045023, 0.0, None),
    (0.0, 0.026, None),
    (4.175837038, 0.25, (1.636, 23.89)),  # 5
    (1.224904538, 0.128, None),
    (2.446900118, 0.463, (1.544, 55.53)),
    (135.7577408, 0.135, None),
    (-1.445858148, 0.597, (1.544, 55.53)),
    (-0.690709966, 0.025, None),  # 10
    (0.846414147, 0.32, (1.642, 22.46)),
    (0.502380913, 0.391, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-89.99882, 4.250502e-01, -1.879788e+00, 5.717732e+00, -1.15925e+01, 2.216392e+01, -4.468135e+01, 2.44192e+01, 3.562005e+01),
    3: (8.475342, 2.052782e-01, 1.148658e-01, -4.691372e+00, 1.01235e+01, -6.686096e+00, -3.424434e+00, 3.663105e+00, 0.0),
    5: (-88.23128, -1.702864e-01, 4.757948e-01, -4.028659e+00, 1.793327e+00, 7.815489e+00, -3.152712e+00, -1.030583e+01, 0.0),
    6: (-6.716217, -4.154931e-01, 1.337415e+00, -3.258356e+00, -1.387396e+00, 1.312269e+01, -1.267465e+01, 2.111782e+00, 0.0),
    7: (-73.27785, 4.681922e-02, -1.178816e+00, 4.874982e+00, -1.553189e+01, 2.502227e+01, -1.545791e+01, 1.356465e+00, 0.0),
    8: (-89.98098, -2.016512e-01, 5.16871e-01, -1.000841e+00, 9.876487e-02, 9.056878e-01, -6.246901e-01, 1.157762e-01, 0.0),
    9: (0.7414423, 4.225488e-01, -5.676837e-01, 2.160569e+00, -4.998174e+00, 6.419815e+00, -4.186805e+00, 1.123191e+00, 0.0),
    10: (-2.604345, -3.502765e-01, 1.548773e+00, -4.665547e+00, 8.037296e+00, -7.398381e+00, 3.633115e+00, -7.52542e-01, 0.0),
    11: (-8.234021, 5.410736e-02, -2.798837e-01, -1.158842e-01, 6.866828e-01, -7.385909e-01, 3.495183e-01, -6.299377e-02, 0.0),
    12: (-3.995475, -8.210487e-02, -1.082485e-01, 1.433799e-01, -7.155699e-02, 1.002214e-02, 3.401108e-03, -9.603108e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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

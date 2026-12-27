"""US9268116B2/embodiment-2: miniature camera lens, 6 elements, 3.78 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.78 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.648, 0.492, (1.544, 55.9)),  # 1
    (30.816, 0.013, None),
    (0.0, 0.107, None),  # 3: stop
    (-3.759, 0.24, (1.64, 23.3)),
    (-31.669, 0.133, None),  # 5
    (2.354, 0.235, (1.64, 23.3)),
    (2.059, 0.232, None),
    (46.55, 0.465, (1.544, 55.9)),
    (-3.988, 0.33, None),
    (-1.896, 0.406, (1.544, 55.9)),  # 10
    (-0.992, 0.183, None),
    (-8.393, 0.801, (1.544, 55.9)),
    (1.377, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.415, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.372, 1.2162e-01, -1.0729e-01, 3.1552e-01, -7.2424e-01, 8.0549e-01, -3.7914e-01),
    2: (-1.0, -1.4605e-02, -4.9334e-02, 1.3215e-01, -5.3851e-01, 8.4634e-01, -5.076e-01),
    4: (-0.87825, 1.3567e-01, -1.0978e-01, 4.409e-02, -3.4681e-01, 1.1126e+00, -8.8583e-01),
    5: (-30.0, 6.8476e-02, -4.4189e-02, -4.1135e-02, 9.8854e-02, 2.0394e-01, -2.1609e-01),
    6: (2.999, -3.3002e-01, 8.1739e-02, -3.3974e-01, 3.9517e-01, -9.3273e-02, 0.0),
    7: (1.9319, -2.265e-01, -2.9738e-02, 1.4694e-02, 1.7162e-02, -2.2954e-02, 3.2777e-03),
    8: (-30.0, -2.5197e-02, -2.1466e-02, 9.2536e-03, -1.946e-03, 2.5795e-03, -4.5674e-03),
    9: (-30.0, -6.9768e-02, -4.9231e-02, -1.3937e-03, 7.7438e-03, 5.7532e-03, 3.947e-03),
    10: (-2.0445, 1.3297e-01, -3.5573e-04, -1.4231e-01, 1.3166e-01, -6.2943e-02, 1.3113e-02),
    11: (-3.6949, -3.6615e-02, 1.7025e-01, -1.1156e-01, 3.1627e-02, -4.6469e-03, 4.6426e-04),
    12: (-1.0, -5.9571e-02, -2.4867e-02, 2.7059e-02, -7.4817e-03, 8.284e-04, 8.0095e-07),
    13: (-8.5441, -5.8798e-02, 2.0639e-02, -6.7998e-03, 1.4333e-03, -1.8522e-04, 1.0634e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

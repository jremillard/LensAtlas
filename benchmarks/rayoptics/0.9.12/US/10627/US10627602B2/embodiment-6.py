"""US10627602B2/embodiment-6: miniature camera lens, 6 elements, 4.28 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 1.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.546, None),  # 1: stop
    (1.621, 0.709, (1.544, 55.9)),
    (4.652, 0.113, None),
    (2.968, 0.23, (1.66, 20.4)),
    (2.089, 0.361, None),  # 5
    (0.0, 0.036, None),
    (8.313, 0.493, (1.544, 55.9)),
    (-21.415, 0.461, None),
    (-2.908, 0.34, (1.639, 23.5)),
    (-2.947, 0.05, None),  # 10
    (2.437, 0.398, (1.544, 55.9)),
    (2.851, 0.423, None),
    (4.106, 0.424, (1.639, 23.5)),
    (1.698, 0.35, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.275, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36124, 1.0415e-02, 1.0483e-02, -1.0622e-02, 1.5147e-02, -8.8152e-03, 2.7202e-03, 0.0),
    3: (-65.887, -3.6971e-02, 5.4835e-02, -8.2197e-03, -2.7709e-02, 2.8013e-02, -9.2374e-03, 0.0),
    4: (-6.6478, -2.0269e-01, 2.3745e-01, -6.9209e-02, -7.8103e-02, 8.5224e-02, -2.7867e-02, 0.0),
    5: (-1.272, -1.309e-01, 1.7656e-01, 5.7095e-03, -1.1273e-01, 9.1921e-02, -1.815e-02, 0.0),
    7: (41.282, -5.9029e-02, -3.2194e-02, 1.0599e-01, -2.3527e-01, 2.808e-01, -1.786e-01, 4.6968e-02),
    8: (-46.334, -3.4331e-02, -4.0673e-02, 6.3012e-02, -1.1605e-01, 1.0799e-01, -5.5383e-02, 1.2131e-02),
    9: (-13.755, -1.7802e-02, -4.4655e-02, 7.0619e-02, -7.9213e-02, 4.9856e-02, -2.0049e-02, 3.5334e-03),
    10: (-9.92, -1.0941e-01, 7.1493e-02, -3.0897e-02, 1.4569e-02, -4.086e-03, 4.2036e-04, 0.0),
    11: (-1.5655, -1.1819e-01, 1.9677e-02, -3.6497e-02, 2.7575e-02, -8.3252e-03, 1.15e-03, -6.0971e-05),
    12: (-1.5818, -1.3738e-03, -6.5913e-02, 3.9679e-02, -1.307e-02, 2.4164e-03, -2.2826e-04, 8.485e-06),
    13: (-27.652, -2.7314e-01, 2.0519e-01, -8.8477e-02, 2.2471e-02, -3.2909e-03, 2.5828e-04, -8.4423e-06),
    14: (-11.03, -1.4328e-01, 7.8311e-02, -3.0141e-02, 7.2384e-03, -1.0194e-03, 7.6972e-05, -2.3948e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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

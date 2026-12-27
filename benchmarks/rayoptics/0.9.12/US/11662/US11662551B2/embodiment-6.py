"""US11662551B2/embodiment-6: miniature camera lens, 4 elements, 3.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.95 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.875, None),  # 1: stop
    (2.294, 1.086, (1.66, 20.4)),
    (2.7, 0.277, None),
    (1.737, 0.377, (1.66, 20.4)),
    (2.436, 0.429, None),  # 5
    (0.0, 0.267, None),
    (-20.628, 1.587, (1.66, 20.4)),
    (-6.197, 0.222, None),
    (1.889, 0.701, (1.66, 20.4)),
    (1.463, 0.5, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.218, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.7224, 2.1342e-02, -1.3507e-02, 1.3721e-02, -6.9393e-03, 1.8835e-03, -2.4687e-04, 9.9218e-06, 0.0, 0.0),
    3: (-0.35118, -4.0973e-02, -1.1611e-02, 1.3662e-02, -7.6821e-03, 2.0811e-03, -2.6579e-04, 1.0391e-05, 0.0, 0.0),
    4: (-2.8361, 6.1946e-03, -3.4356e-02, 3.0616e-02, -4.7089e-02, 2.9626e-02, -7.6548e-03, 7.0805e-04, 0.0, 0.0),
    5: (0.1972, 1.528e-02, -4.6947e-02, 7.6292e-03, -8.9709e-03, 1.7539e-03, 3.1117e-03, -1.0363e-03, 0.0, 0.0),
    7: (87.407, -4.7687e-02, 2.8385e-01, -1.0376e+00, 2.0485e+00, -2.433e+00, 1.7797e+00, -7.8523e-01, 1.9182e-01, -1.9946e-02),
    8: (-20.039, -2.4662e-01, 3.2101e-01, -2.9921e-01, 1.9371e-01, -8.4965e-02, 2.454e-02, -4.405e-03, 4.4013e-04, -1.8561e-05),
    9: (-14.413, -1.8612e-01, 1.1153e-01, -4.3055e-02, 1.0472e-02, -1.2301e-03, -1.9921e-05, 2.2946e-05, -2.4015e-06, 8.2522e-08),
    10: (-2.4493, -2.0607e-01, 1.207e-01, -5.1327e-02, 1.5427e-02, -3.1964e-03, 4.3905e-04, -3.759e-05, 1.7965e-06, -3.6391e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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

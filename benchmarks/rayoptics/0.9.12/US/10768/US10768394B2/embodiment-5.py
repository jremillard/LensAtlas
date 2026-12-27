"""US10768394B2/embodiment-5: miniature camera lens, 4 elements, 1.7 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.7 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.771, 0.12, (1.536, 56.1)),  # 1
    (-0.825, -0.056, None),
    (0.0, 0.316, None),  # 3: stop
    (10.82, 0.495, (1.535, 56)),
    (7.766, 0.351, None),  # 5
    (1.585, 0.897, (1.535, 56)),
    (-0.875, 0.563, None),
    (-0.395, 0.659, (1.641, 19.5)),
    (-0.523, 0.2, None),
    (0.0, 0.21, (1.508, 64.2)),  # 10
    (0.0, 0.145, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5177, 2.4095e-01, -1.8414e-01, 2.184e+00, -5.7365e+00, 0.0, 0.0, 0.0),
    2: (1.6628, 7.5995e-01, 2.8482e+00, -1.1923e+01, 7.0186e+01, 0.0, 0.0, 0.0),
    4: (68.668, -7.5576e-01, 4.2595e-01, -1.5681e+00, -1.0346e+01, 2.6924e+01, 0.0, 0.0),
    5: (54.22, -1.0648e+00, 1.3593e+00, -5.8229e+00, 1.6048e+01, -2.631e+01, 1.7342e+01, 0.0),
    6: (-3.8643, -2.8901e-01, -2.6326e-01, 1.0344e+00, -4.1468e+00, 5.6967e+00, -2.3759e+00, 0.0),
    7: (-0.86129, 3.1314e-01, -7.4667e-01, 1.2241e+00, -1.788e+00, 1.4349e+00, -4.0608e-01, 0.0),
    8: (-1.997, -1.3272e-01, 2.8005e-02, 1.636e-01, -5.0256e-02, -3.6392e-02, 1.528e-02, 0.0),
    9: (-2.002, 1.5638e-01, -5.2412e-01, 7.1035e-01, -5.3613e-01, 2.2361e-01, -4.5118e-02, 3.0422e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

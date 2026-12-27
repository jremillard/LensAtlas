"""US10302916B2/embodiment-7: miniature camera lens, 4 elements, 3.28 mm, f/1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.28 / 1.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.186, None),  # 1: stop
    (2.695, 0.848, (1.536, 55.9)),
    (-34.563, 0.154, None),
    (0.0, 0.285, None),
    (0.0, 0.29, (1.647, 19.5)),  # 5
    (163.655, 0.605, None),
    (-0.813, 0.447, (1.597, 26)),
    (-1.054, -0.587, None),
    (0.0, 0.667, None),
    (1.445, 0.961, (1.647, 19.5)),  # 10
    (1.848, 1.0, None),
    (0.0, 0.3, (1.51, 64.2)),
    (0.0, 0.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.9285, 5.0934e-02, -2.815e-02, -1.2259e-02, 1.6621e-02, -8.0325e-03, 0.0, 0.0),
    3: (-61.655, -1.9132e-02, -5.6666e-02, 2.6272e-02, -8.3309e-03, 7.2637e-04, 0.0, 0.0),
    5: (0.0, 6.6321e-02, -3.2008e-01, 3.5431e-01, -2.9922e-01, 1.3723e-01, -2.2756e-02, 0.0),
    6: (2.0, 1.1054e-01, -2.0958e-01, 9.5378e-02, 5.6091e-02, -1.1059e-01, 5.6037e-02, -9.2837e-03),
    7: (-0.98026, 5.1378e-01, -7.2344e-01, 6.4565e-01, -3.1461e-01, 8.5811e-02, -1.0776e-02, 1.6441e-04),
    8: (-0.62196, 1.8479e-01, -3.4366e-01, 5.5125e-01, -5.5799e-01, 3.3607e-01, -1.0066e-01, 1.1588e-02),
    10: (-1.5894, -1.3994e-01, 8.253e-02, -3.1377e-02, 5.986e-03, -6.8703e-05, -1.608e-04, 1.7538e-05),
    11: (-0.72105, -1.2883e-01, 6.0888e-02, -2.5676e-02, 6.8007e-03, -1.0003e-03, 6.2093e-05, -3.0544e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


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

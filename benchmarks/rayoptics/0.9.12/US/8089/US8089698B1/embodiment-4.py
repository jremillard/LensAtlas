"""US8089698B1/embodiment-4: wide-angle lens, 4 elements, 0.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.69 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.8909, 1.3, (1.53, 55.8)),  # 1
    (0.70062, 2.156, None),
    (3.0065, 1.476, (1.634, 23.8)),
    (-10.1667, 0.716, None),
    (0.0, 0.159, None),  # 5: stop
    (3.2961, 0.88, (1.514, 56.8)),
    (128.437, 0.118, None),
    (2.96919, 1.194, (1.514, 56.8)),
    (-1.13496, 0.401, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.84791, -1.61005e-03, 1.8523e-05, 3.25524e-07, -5.76104e-09),
    2: (-0.917395, -4.03922e-02, -2.4645e-03, 1.73357e-03, -5.66766e-04),
    3: (-0.359662, -4.74113e-03, 4.43449e-03, -3.04741e-04, -1.35792e-05),
    4: (-1.0, 2.13909e-02, -1.9399e-03, -2.68589e-04, 2.12823e-04),
    6: (1.68094, -2.66969e-03, 1.14775e-02, -1.07163e-02, 2.85559e-03),
    7: (-1.0, -8.16151e-02, -6.57381e-02, 7.46727e-02, -1.88749e-02),
    8: (-1.0, -1.49597e-01, 6.62732e-02, -1.27487e-01, 3.89862e-02),
    9: (-0.57781, 1.9837e-01, -2.94581e-02, -3.09593e-02, 1.0684e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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

"""US10698176B2/example-2: wide-angle lens, 4 elements, 3.37 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.37 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.0, 0.4, (1.5348, 55.7)),  # 1
    (1.842, 0.83, None),
    (-50.695, 2.61, (1.5348, 55.7)),
    (-7.741, -0.076, None),  # 4: stop
    (0.0, 0.997, None),  # 5
    (2.475, 1.75, (1.5348, 55.7)),
    (-2.165, 0.079, None),
    (-3.481, 0.4, (1.6503, 21.5)),
    (21.924, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 4.194, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.08e-02, -1.498e-03, -1.69e-03, 3.998e-04),
    4: (0.02257, -3.692e-02, 1.013e-02, -3.402e-03, 7.643e-04),
    6: (0.0, -2.456e-02, 4.517e-03, -9.884e-04, 1.009e-04),
    7: (-0.3293, 7.163e-03, 9.16e-03, -2.902e-03, 3.874e-04),
    8: (0.0, -3.772e-02, 2.307e-02, -6.6e-03, 7.088e-04),
    9: (0.0, -2.508e-02, 1.272e-02, -2.944e-03, 2.822e-04),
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

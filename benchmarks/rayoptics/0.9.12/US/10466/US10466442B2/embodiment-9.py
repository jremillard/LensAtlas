"""US10466442B2/embodiment-9: telephoto lens, 4 elements, 3.29 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 732.0
STOP = 1
EPD = 3.29 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.018, None),  # 1: stop
    (0.0, 0.317, (1.451, 67.8)),
    (0.0, 0.018, None),
    (0.0, 0.403, (1.508, 64.2)),
    (0.0, 0.098, None),  # 5
    (1.964, 0.756, (1.966, 25.5)),
    (4.912, 0.037, None),
    (0.793, 0.382, (1.634, 20.4)),
    (0.608, 0.744, None),
    (-1.13, 0.244, (1.634, 20.4)),  # 10
    (-1.487, 0.276, None),
    (-1.465, 0.611, (1.535, 56)),
    (-0.826, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.5654, 9.7911e-02, 4.6181e-02, 2.2083e-01, -2.7401e-01, 7.799e-02),
    9: (-1.1175, 4.858e-01, -7.3103e-02, 1.9935e+00, -7.2919e+00, -4.1882e+00),
    10: (-0.13184, 2.4863e-01, -2.2242e+00, 2.0679e+01, -1.1574e+02, 9.6932e+01),
    11: (-30.284, -6.4304e-02, 5.2059e+00, -7.9275e+00, 1.8318e+01, -5.3225e+01),
    12: (1.8945, 6.3669e-01, -8.751e-01, 8.2904e+00, -1.6693e+01, 1.0725e+01),
    13: (-0.059682, 1.1271e-01, -4.37e-01, 1.9741e+00, -3.4329e+00, 4.027e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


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

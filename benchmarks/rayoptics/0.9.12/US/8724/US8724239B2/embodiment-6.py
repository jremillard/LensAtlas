"""US8724239B2/embodiment-6: wide-angle lens, 3 elements, 0.91 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.91 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-23.618328, 0.278, (1.514, 56.8)),  # 1
    (0.619045, 0.496, None),
    (0.0, -0.016, None),  # 3: stop
    (0.805924, 0.658, (1.544, 55.9)),
    (-0.404621, 0.05, None),  # 5
    (-10.601055, 0.24, (1.64, 23.3)),
    (0.829271, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.23639e+00, -2.79019e+00, 2.80701e+00, -8.31577e-01, -7.47033e-01),
    2: (-0.678302, 2.87232e+00, 1.65699e+01, -1.24837e+02, 4.62525e+02, 0.0),
    4: (-36.3547, 6.97424e+00, -1.14304e+02, 1.10923e+03, -5.31099e+03, 0.0),
    5: (-0.781998, 2.10549e+00, -2.44078e+01, 1.36839e+02, -3.80096e+02, 0.0),
    6: (77.7173, -1.42938e+00, -1.93794e+01, 9.44129e+01, -3.53991e+02, -6.28832e+02),
    7: (-0.30742, -2.97834e+00, 6.04822e+00, -1.38822e+01, 1.06431e+01, 1.1457e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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

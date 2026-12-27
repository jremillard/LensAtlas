"""US8780460B2/embodiment-6: miniature camera lens, 5 elements, 1.95 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.95 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.094, None),  # 1: stop
    (1.143, 0.349, (1.544, 55.9)),
    (2.985, 0.107, None),
    (1.302, 0.18, (1.64, 23.3)),
    (1.264, 0.172, None),  # 5
    (-2.341, 0.458, (1.544, 55.9)),
    (-0.541, 0.07, None),
    (-0.428, 0.19, (1.64, 23.3)),
    (-0.532, 0.035, None),
    (1.422, 0.324, (1.544, 55.9)),  # 10
    (0.56, 0.4, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15289, -7.1592e-02, 3.5538e-01, -4.8821e+00, 1.8802e+01, -3.9386e+01, -1.4193e+00, 0.0),
    3: (1.6921, -7.9344e-01, -1.2455e-01, -8.6323e-01, -9.5748e-01, -2.0423e+00, -1.0239e+01, 0.0),
    4: (0.14007, -1.1926e+00, -1.804e+00, -4.6316e+00, 2.6554e+01, -3.2784e+01, -1.7379e+01, 0.0),
    5: (-0.80069, -4.2658e-01, -2.3912e+00, 2.6669e+00, 1.3844e+01, -4.6017e+01, 3.137e+01, 0.0),
    6: (0.61053, -1.3401e-01, -4.7036e-01, 4.9181e+00, -9.1908e+00, -2.6452e-01, 3.826e+01, -5.5416e+01),
    7: (-1.4588, 3.2918e-01, -7.0597e-01, 2.4089e+00, -6.2803e+00, 5.7473e+00, 9.5216e+00, 0.0),
    8: (-2.6174, 6.871e-01, -3.6764e-01, 3.1004e+00, -1.9212e+01, 3.9602e+01, -3.4609e+01, 6.9904e+00),
    9: (-3.7665, 3.4752e-02, 1.7886e+00, -5.1394e+00, 8.7862e+00, -8.6126e+00, 3.5353e+00, -2.092e-01),
    10: (-0.27525, -1.5286e+00, 3.8842e+00, -7.985e+00, 1.0985e+01, -8.9136e+00, 3.8619e+00, -6.9368e-01),
    11: (-5.597, -5.668e-01, 1.1672e+00, -1.9252e+00, 2.031e+00, -1.3255e+00, 4.8611e-01, -7.5555e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

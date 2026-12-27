"""US10908391B2/embodiment-1: miniature camera lens, 4 elements, 1.86 mm, f/1.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.86 / 1.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (1.103, 0.298, (1.617, 23.5)),
    (1.073, 0.277, None),
    (1.661, 0.527, (1.617, 23.5)),
    (-16.584, 0.215, None),  # 5
    (-1.331, 0.365, (1.617, 23.5)),
    (-1.107, 0.03, None),
    (0.78, 0.25, (1.617, 23.5)),
    (0.716, 0.5, None),
    (0.0, 0.21, (1.508, 64.2)),  # 10
    (0.0, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1806, 9.7721e-02, -9.2995e-01, 3.5615e+00, -7.5211e+00, 7.8463e+00, -3.2932e+00, 0.0),
    3: (-10.654, 7.1685e-01, -1.8659e+00, 3.4119e+00, -4.6549e+00, 3.4924e+00, -1.238e+00, 0.0),
    4: (0.25002, -2.3706e-01, 1.1358e+00, -5.2154e+00, 1.1905e+01, -1.4152e+01, 6.159e+00, 0.0),
    5: (-32.596, 2.1241e-02, -7.2013e-02, -1.8384e+00, 4.7243e+00, -4.6829e+00, 1.6423e+00, 0.0),
    6: (-0.40183, 5.3617e-01, -1.3148e+00, -1.1737e+00, 1.0729e+01, -1.6648e+01, 1.087e+01, -2.6867e+00),
    7: (-0.44095, 2.0555e-01, -1.239e+00, 4.5784e+00, -8.9943e+00, 1.1303e+01, -7.3983e+00, 1.8513e+00),
    8: (-1.0229, -9.4572e-01, 1.3225e+00, -3.1342e+00, 5.3894e+00, -5.2492e+00, 2.505e+00, -4.4784e-01),
    9: (-4.7147, 2.3313e-01, -1.4145e+00, 2.4735e+00, -2.4434e+00, 1.3956e+00, -4.3662e-01, 5.8604e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

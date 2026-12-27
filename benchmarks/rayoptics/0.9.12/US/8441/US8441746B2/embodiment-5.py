"""US8441746B2/embodiment-5: miniature camera lens, 6 elements, 0.97 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.97 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.958, 1.17, (1.804, 46.6)),  # 1
    (2.638, 1.933, None),
    (-5.2304, 3.349, (1.633, 23.4)),
    (-2.30201, 0.161, None),
    (0.0, 0.129, None),  # 5: stop
    (-1.25437, 0.45, (1.53, 55.8)),
    (-9.8235, 0.1, None),
    (1.35226, 1.269, (1.53, 55.8)),
    (-0.82452, 0.166, None),
    (-0.69618, 0.367, (1.633, 23.4)),  # 10
    (14.2136, 0.1, None),
    (5.2461, 1.859, (1.544, 55.9)),
    (-0.95445, 0.506, None),
    (0.0, 0.2, (1.516, 64.1)),
    (0.0, 0.372, None),  # 15
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.219, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-80.0, -1.3088e-02, 1.74284e-03, -5.60568e-05, -2.44493e-06, 2.33217e-19),
    4: (-22.4775, -5.34903e-02, 1.36078e-01, -1.26551e-01, 4.79505e-02, 2.33965e-19),
    6: (-10.9158, 2.20476e-02, -2.72723e-02, 2.13114e-01, -5.70982e-01, 2.33965e-19),
    7: (-78.0387, -1.01996e-01, -2.4991e-04, -6.20836e-02, 2.13204e-02, 2.33965e-19),
    8: (-7.57097, -3.44609e-02, -1.48739e-02, -2.49418e-02, -1.78498e-02, 2.33965e-19),
    9: (-2.94387, 1.53297e-03, -2.94583e-02, -4.12885e-03, -4.03114e-03, 2.33965e-19),
    10: (-2.32809, 1.8218e-02, 6.2664e-04, -2.51547e-03, 9.65246e-04, 2.33965e-19),
    11: (58.8958, 7.2794e-03, 3.06996e-03, -1.83382e-03, -4.41455e-04, 0.0),
    12: (0.761182, -5.47247e-04, -6.81946e-03, 3.36934e-03, -5.74345e-04, 0.0),
    13: (-1.86996, 1.42503e-02, 2.03207e-03, -2.42929e-03, 5.71262e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

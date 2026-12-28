"""US8508861B2/embodiment-5: wide-angle lens, 5 elements, 2.27 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.27 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.1238, 1.3, (1.535, 56.3)),  # 1
    (1.6, 3.382, None),
    (-41.7548, 1.8, (1.633, 23.4)),
    (-4.1154, 0.379, None),
    (0.0, 0.173, None),  # 5: stop
    (-13.587, 1.244, (1.535, 56.3)),
    (-1.78113, 0.08, None),
    (17.7305, 0.4, (1.65, 21.4)),
    (2.04781, 0.2, None),
    (5.2426, 1.096, (1.535, 56.3)),  # 10
    (-5.2619, 1.5, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.7, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 1.286, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.541742, 5.36621e-04, -6.95998e-05, 1.88527e-06, -1.47662e-08, 0.0, 0.0),
    2: (-0.763361, 1.10464e-02, 1.17812e-03, 3.04088e-04, -2.42901e-07, 0.0, 0.0),
    3: (101.413, -1.33802e-02, -2.51058e-04, -4.45323e-04, 9.34199e-05, 0.0, 0.0),
    4: (-25.4194, -4.33064e-02, 1.85721e-02, -5.78485e-03, 8.00866e-04, 0.0, 0.0),
    6: (0.0, -9.03057e-03, -3.37789e-02, 3.1321e-02, -2.24938e-02, 0.0, 0.0),
    7: (0.337664, 3.96691e-02, -3.78724e-02, 2.06769e-02, -4.19004e-03, 0.0, 0.0),
    8: (-50.0, -6.2613e-02, -1.76049e-02, 1.48399e-02, -3.40618e-03, 0.0, 0.0),
    9: (-3.25544, -3.87142e-02, 8.447e-03, -6.21278e-04, -1.77892e-04, 0.0, 0.0),
    10: (1.34016, 1.45063e-02, -9.82087e-03, 2.57506e-03, -2.5226e-04, -1.48324e-05, 3.6107e-06),
    11: (-2.12649, -3.76575e-03, -1.21103e-03, 8.83866e-04, -4.51049e-05, 3.59946e-06, 3.69559e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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

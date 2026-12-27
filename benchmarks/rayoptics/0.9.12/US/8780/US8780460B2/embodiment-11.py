"""US8780460B2/embodiment-11: miniature camera lens, 5 elements, 1.9 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.9 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.053, None),  # 1: stop
    (2.617, 0.331, (1.535, 56.3)),
    (-2.697, 0.127, None),
    (4.566, 0.224, (1.633, 23.4)),
    (-88.838, 0.113, None),  # 5
    (-0.845, 0.496, (1.535, 56.3)),
    (-0.502, 0.07, None),
    (-0.507, 0.19, (1.633, 23.4)),
    (-0.766, 0.035, None),
    (0.809, 0.356, (1.583, 30.2)),  # 10
    (0.504, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.327, -3.601e-01, -1.4276e+00, -3.5293e+00, -1.9519e+01, -3.1962e+01, -1.4226e+00, 0.0),
    3: (-64.004, -2.1781e+00, 1.7028e+00, -7.4043e+00, 1.059e+01, 3.5353e+01, -2.1633e+02, -2.9764e+01),
    4: (-100.0, -1.6314e+00, -3.8897e+00, -5.7132e+00, 7.8698e+01, -1.8632e+02, 2.8253e+02, 0.0),
    5: (-100.0, -1.8127e-01, -4.3548e+00, 7.5315e+00, 1.1192e+01, -6.146e+01, 7.7158e+01, 0.0),
    6: (-5.7421, -3.7633e-01, 1.2827e-01, 5.3707e+00, -8.9582e+00, -5.9764e+00, 3.418e+01, 0.0),
    7: (-0.69933, 6.2986e-01, -7.813e-01, 3.6553e+00, -3.6905e+00, 4.5351e+00, -4.8811e+00, 7.783e+00),
    8: (-4.1026, 5.7456e-01, -7.6347e-01, 4.429e+00, -2.0104e+01, 3.6864e+01, -3.0724e+01, -5.6624e-01),
    9: (-7.9133, 6.7856e-01, 9.044e-01, -5.367e+00, 9.1903e+00, -8.1415e+00, 3.6159e+00, -7.50631e-01),
    10: (-0.874165, -1.47633e+00, 3.93063e+00, -8.11682e+00, 1.08178e+01, -8.78014e+00, 3.94115e+00, -6.366e-02),
    11: (-4.2133, -4.4994e-01, 1.1148e+00, -1.9547e+00, 2.0786e+00, -1.3083e+00, 4.4608e-01, 0.0),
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

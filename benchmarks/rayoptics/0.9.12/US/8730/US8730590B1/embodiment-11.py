"""US8730590B1/embodiment-11: miniature camera lens, 4 elements, 1.48 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.48 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (1.379, 0.426, (1.616, 49.34)),  # 1
    (1.275, 0.264, None),
    (0.0, 0.081, None),  # 3: stop
    (3.274, 0.571, 1.507),
    (-1.631, 0.155, None),  # 5
    (-0.6, 0.48, (1.528, 5.64)),
    (-0.637, 0.03, None),
    (0.736, 0.48, (1.616, 6.82)),
    (0.67, 0.45, None),
    (0.0, 0.2, 1.51),  # 10
    (0.0, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.8175, 2.944e-01, 5.2624e-02, 1.5661e-01, -8.2634e-02, 3.1994e-01, 0.0, 0.0),
    2: (-7.3405, 9.1778e-01, -1.0683e+00, 5.183e+00, -9.75e+00, 3.6424e+00, 0.0, 0.0),
    4: (-1.0, -2.8267e-01, 1.4903e+00, -1.8145e+01, 8.363e+01, -1.6675e+02, 0.0, 0.0),
    5: (1.9072, 2.7332e-01, -1.8018e+00, 4.8808e+00, -7.4927e+00, 3.2882e+00, 0.0, 0.0),
    6: (-7.2566, -1.4192e+00, 2.5032e+00, -7.9163e+00, 2.3346e+01, -2.0352e+01, 0.0, 0.0),
    7: (-0.42852, -2.1862e-01, 4.0082e-01, 7.511e-01, -3.6589e+00, 6.2653e+00, 0.0, 0.0),
    8: (-5.8834, 2.9998e-01, -2.1346e+00, 5.4151e+00, -7.4614e+00, 5.7949e+00, -2.3904e+00, 3.9915e-01),
    9: (-2.4599, -4.4843e-01, 2.0428e-01, 5.2293e-01, -9.4715e-01, 6.723e-01, -2.3104e-01, 3.1378e-02),
}  # fmt: skip

ELEMENTS = {2: 4}  # number: front surface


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
        sm.add_surface(
            [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
        )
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

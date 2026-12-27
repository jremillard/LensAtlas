"""US9798105B2/embodiment-9: wide-angle lens, 4 elements, 1.43 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.43 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.662, 1.49, (1.544, 56)),  # 1
    (3.101, 1.678, None),
    (7.715, 1.65, (1.66, 20.4)),
    (4.545, 0.194, None),
    (0.0, 0.051, None),  # 5: stop
    (1.369, 1.22, (1.544, 56)),
    (-1.054, 0.129, None),
    (8.333, 0.354, (1.634, 23.8)),
    (1.241, 0.2, None),
    (0.0, 0.42, (1.517, 64.2)),  # 10
    (0.0, 0.2, None),
    (0.0, 0.6, (1.517, 64.2)),
    (0.0, 0.822, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.615, 7.1822e-03, -4.019e-04, 1.1968e-05, -1.701e-07),
    2: (-17.761, 1.1697e-01, -3.37e-02, 1.3192e-02, 0.0),
    3: (-0.23509, -4.6613e-02, 1.8186e-02, -1.5037e-02, 3.888e-03),
    4: (34.38, -1.8422e-01, 9.1967e-02, 3.967e-02, -3.4326e-01),
    6: (-2.0382, -8.8644e-02, 1.1529e-01, -1.7692e-01, 0.0),
    7: (-1.4371, 1.008e-01, -2.455e-01, 1.541e-01, -8.2296e-02),
    8: (-48.452, -3.7871e-01, 3.6087e-01, -6.6833e-01, 3.9683e-01),
    9: (-8.953, -1.0106e-01, 2.6459e-02, -1.4171e-02, 1.5614e-02),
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

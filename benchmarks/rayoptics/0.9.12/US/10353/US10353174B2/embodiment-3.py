"""US10353174B2/embodiment-3: miniature camera lens, 4 elements, 0.877 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.877 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.07910799, 3.098, (1.565, 58)),  # 1
    (1.857944684, 5.966, None),
    (7.806440596, 9.863, (1.661, 20.4)),  # 3: stop
    (5.002381741, 0.055, None),
    (0.0, -0.005, None),  # 5
    (4.127666152, 0.823, (1.565, 58)),
    (-2.643454474, 1.187, None),
    (-10.1156364, 1.58, (1.565, 58)),
    (-1.481884808, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-26.92627, -3.730245e-06, -2.878063e-07, 1.579614e-09, -2.485202e-12),
    2: (-1.8240297, 5.303109e-03, -8.798417e-05, 9.720279e-06, -8.190281e-07),
    4: (0.536112, 1.502348e-03, -9.985099e-05, 3.373301e-06, -7.729027e-08),
    5: (24.73554, 1.80407e-03, -3.955315e-02, 4.834148e-02, -5.60186e-02),
    6: (-6.571346, 6.025421e-03, -1.343825e-02, -6.536554e-03, 5.616476e-03),
    7: (-4.06847, -2.644356e-02, 4.915455e-03, -1.240711e-02, -2.086211e-03),
    8: (-51.0, -1.234871e-02, 1.964727e-02, -4.657142e-03, 3.812161e-04),
    9: (-3.057448, 3.05178e-05, 1.888134e-03, 2.346083e-03, -3.270525e-04),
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

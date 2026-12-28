"""US8649115B2/embodiment-6: miniature camera lens, 5 elements, 3.08 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.08 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (5.974, 0.448, (1.535, 56.3)),
    (-1.914, 0.107, None),
    (-9.517, 0.283, (1.65, 21.4)),
    (-17.18, 0.348, None),  # 5
    (-2.338, 0.24, (1.65, 21.4)),
    (-13.63, 0.11, None),
    (-15.553, 1.138, (1.514, 56.8)),
    (-0.684, 0.178, None),
    (-67.567, 0.414, (1.535, 56.3)),  # 10
    (0.703, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-41.759, -1.3075e-01, -1.3034e-01, -2.061e-01, -2.3026e-01, 3.5256e-02, -7.8809e-02),
    3: (-13.712, -3.079e-01, -1.0666e-01, 1.9409e-01, -2.3853e-01, -2.9449e-01, 1.4814e-01),
    4: (-34.318, -1.0239e-02, -4.1099e-01, 5.8749e-01, -9.5456e-01, 1.2848e+00, -3.2624e-01),
    5: (-1.0, -7.438e-02, -3.4313e-01, 3.6668e-01, -3.2468e-01, 2.1951e-01, 1.7411e-01),
    6: (-9.5988, -1.4354e-01, -7.2286e-02, 3.8259e-02, 3.9653e-01, -2.5128e-01, 0.0),
    7: (-9.7364, 2.6119e-02, -6.8925e-02, 1.4874e-01, -4.6764e-02, -8.7201e-03, 0.0),
    8: (-3.4086, -1.9039e-02, 1.2546e-01, -2.3689e-01, 2.6811e-01, -1.3433e-01, 2.4442e-02),
    9: (-3.5033, -1.934e-01, 2.1955e-01, -1.6249e-01, 6.295e-02, 1.8491e-03, -3.4449e-03),
    10: (-50.0, -7.1273e-02, 5.5718e-03, -9.0045e-04, 1.2268e-03, 1.4068e-04, -1.5125e-04),
    11: (-5.1537, -7.4867e-02, 2.8479e-02, -9.3437e-03, 1.7506e-03, -1.7093e-04, 5.924e-06),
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

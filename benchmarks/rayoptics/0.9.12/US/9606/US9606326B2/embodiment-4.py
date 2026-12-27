"""US9606326B2/embodiment-4: miniature camera lens, 6 elements, 3.226 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.226 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.0506, None),  # 1: stop
    (2.7629, 0.3452, (1.565, 58)),
    (10.3213, 0.4103, None),
    (18.128, 0.23, (1.65, 21.4)),
    (4.7764, 0.05, None),  # 5
    (4.2339, 0.6831, (1.565, 58)),
    (11.9135, 0.2425, None),
    (-9.2544, 1.0859, (1.565, 58)),
    (-0.912, 0.05, None),
    (-1.5115, 0.372, (1.65, 21.4)),  # 10
    (-1.7194, 0.05, None),
    (1.5141, 0.392, (1.583, 30.2)),
    (0.6274, 1.0, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.1819, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (2.578127, -3.76949e-02, -1.67174e-02, -2.78799e-02, -2.50835e-02, 0.0, 0.0),
    3: (7.020191, -4.75665e-02, -5.20253e-02, 1.33716e-02, -6.6392e-02, 0.0, 0.0),
    4: (50.0, -7.33704e-02, -9.76e-02, 6.97754e-02, -7.72699e-02, 0.0, 0.0),
    5: (-25.742284, -6.76791e-02, 9.24872e-03, -1.97034e-02, 5.09636e-03, 0.0, 0.0),
    6: (-47.120764, -2.90355e-02, 2.27382e-02, -6.66589e-03, 7.55826e-04, 0.0, 0.0),
    7: (-24.90664, -2.95349e-02, -1.19767e-02, -2.37353e-03, -4.41275e-04, 0.0, 0.0),
    8: (-50.0, 1.38112e-02, -1.38431e-02, -1.2152e-02, 1.15221e-03, 6.6035e-04, -4.28428e-04),
    9: (-2.122558, 3.61266e-02, -3.17102e-02, 3.13942e-03, 1.41402e-04, -1.15712e-04, 5.46719e-05),
    10: (-0.481508, 1.49566e-02, 8.28136e-03, -7.80129e-03, 2.45859e-03, 2.5079e-04, -2.73237e-05),
    11: (-0.490325, -1.21327e-02, 1.08669e-02, 1.50118e-03, -9.91356e-04, 0.0, 0.0),
    12: (-17.26998, -5.59544e-02, 8.34136e-03, -1.64227e-03, -4.42214e-04, 2.02274e-06, -1.93157e-07),
    13: (-3.348543, -4.19252e-02, 8.09734e-03, -9.76755e-04, 4.21678e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

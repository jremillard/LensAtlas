"""US10310230B2/embodiment-5: camera lens, 5 elements, 11.01 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.01 / 2.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.329, None),  # 1: stop
    (3.919, 2.2, (1.545, 56.1)),
    (-4.231, 0.129, None),
    (-3.116, 0.23, (1.614, 26)),
    (7.293, 0.641, None),  # 5
    (3.378, 0.483, (1.671, 19.3)),
    (3.105, 0.414, None),
    (0.0, -0.303, None),
    (3.932, 1.798, (1.661, 20.3)),
    (-451.671, 0.619, None),  # 10
    (-138.559, 0.626, (1.614, 26)),
    (5.021, 1.26, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.888, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.38629, -1.7738e-03, 3.9844e-04, -3.0914e-04, 5.9167e-05, -8.6203e-06, 0.0, 0.0),
    3: (-7.2927, 7.2351e-03, 8.0146e-03, -1.3651e-02, 6.5039e-03, -1.4753e-03, 1.3463e-04, 0.0),
    4: (-1.937, 3.7326e-02, -1.154e-02, 4.2187e-04, 4.6932e-04, 1.9023e-04, -1.783e-04, 3.0571e-05),
    5: (-4.2233, -6.8981e-03, -1.1048e-02, 1.7635e-02, -1.006e-02, 3.7263e-03, -8.9241e-04, 9.6825e-05),
    6: (-7.2439, -3.6793e-02, 3.7108e-03, 6.4597e-03, -1.7412e-03, 9.6069e-05, 9.6253e-06, 0.0),
    7: (-0.35029, -9.0544e-02, 9.434e-02, -6.4501e-02, 2.4614e-02, -4.6211e-03, 3.3216e-04, 0.0),
    9: (1.5471, -4.3639e-02, 8.4042e-02, -6.4106e-02, 2.4129e-02, -4.5316e-03, 3.3528e-04, 0.0),
    10: (50.0, -3.4595e-03, 2.0594e-02, -1.0794e-02, 3.9613e-03, -1.0495e-03, 1.8277e-04, 0.0),
    11: (50.0, -7.7822e-02, 3.2145e-02, -1.0568e-02, 1.6093e-03, 7.467e-05, 0.0, 0.0),
    12: (4.8264, -6.9243e-02, 2.4434e-02, -8.6822e-03, 1.8208e-03, -1.7601e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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

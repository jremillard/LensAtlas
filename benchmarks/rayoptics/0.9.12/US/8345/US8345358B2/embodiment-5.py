"""US8345358B2/embodiment-5: camera lens, 6 elements, 3.36 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.36 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.5532, 0.8, (1.53, 55.8)),  # 1
    (1.51843, 3.007, None),
    (2.87522, 1.346, (1.53, 55.8)),
    (42.9185, 0.218, None),
    (0.0, 1.466, None),  # 5: stop
    (4.252, 1.751, (1.755, 52.3)),
    (-3.509, 0.01, (1.514, 38.8)),
    (-3.509, 0.3, (1.847, 23.8)),
    (15.846, 0.744, None),
    (9.2601, 1.2, (1.53, 55.8)),  # 10
    (-26.8168, 1.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 1.363, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.759131, -3.64147e-03, -6.26993e-05, 1.82703e-06, -2.49451e-07),
    2: (-1.06188, 1.72315e-02, -5.42813e-04, 4.71397e-04, -8.03152e-05),
    3: (1.02585, -2.45784e-03, 9.49002e-04, -3.45011e-04, 6.80114e-05),
    4: (-1.0, 5.62837e-03, 6.4015e-03, -2.92462e-03, 1.16018e-03),
    10: (-9.89213, -2.63212e-02, 2.20131e-03, -2.15527e-03, 3.08103e-04),
    11: (-1.0, -8.95045e-03, -8.75349e-04, -1.08664e-04, 3.49265e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10}  # number: front surface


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

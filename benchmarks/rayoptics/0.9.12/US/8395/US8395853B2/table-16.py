"""US8395853B2/table-16: miniature camera lens, 5 elements, 2.94 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.94 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.049762, 0.326, (1.535, 56.3)),  # 1
    (1.010999, 1.06, None),
    (0.0, 0.128, None),  # 3: stop
    (23.346058, 0.629, (1.633, 23.4)),
    (-4.812962, 0.07, None),  # 5
    (2.864002, 1.004, (1.678, 55.2)),
    (-1.882019, 0.117, None),
    (-1.688805, 0.398, (1.633, 23.4)),
    (5.116719, 0.696, None),
    (2.485744, 0.8, (1.53, 55.8)),  # 10
    (57.804779, 1.5, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.459, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.206969, 3.91374e-03, -7.35595e-03, -2.543e-03, 1.11018e-03, 0.0),
    2: (-1.23829, 1.57716e-01, -8.54424e-03, 1.78758e-01, -2.57209e-01, 1.30021e-01),
    4: (0.0, 2.42298e-02, 2.38927e-02, -4.48059e-02, 2.81921e-02, 0.0),
    5: (-10.9684, -6.34729e-03, 3.75036e-03, 5.47458e-03, 2.91167e-03, 0.0),
    6: (-0.333613, 1.34847e-03, -1.74429e-04, -2.14729e-03, 0.0, 0.0),
    7: (-0.310628, -1.82845e-03, 4.09629e-03, -3.10081e-05, 2.32027e-04, 0.0),
    8: (-1.21806, 4.87072e-03, -5.55107e-04, 2.47541e-03, 9.81562e-04, 0.0),
    9: (5.34119, 1.3628e-03, 1.66484e-02, -1.53711e-03, 8.68611e-04, 0.0),
    10: (-4.97037, 2.74505e-02, -2.49321e-03, 6.00684e-04, -1.35884e-04, 0.0),
    11: (-1.0, 4.89116e-02, 2.06213e-03, -8.6964e-04, -1.06119e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

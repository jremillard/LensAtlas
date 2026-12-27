"""US7920340B2/embodiment-4: miniature camera lens, 4 elements, 6.14 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.14 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.324, None),  # 1: stop
    (1.91107, 0.899, (1.544, 55.9)),
    (-29.4597, 0.073, None),
    (-32.8263, 0.365, (1.632, 23.4)),
    (4.0572, 1.138, None),  # 5
    (-2.11102, 1.354, (1.53, 55.8)),
    (-1.51931, 0.54, None),
    (5.1224, 0.523, (1.53, 55.8)),
    (1.86351, 0.78, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 1.032, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0912349, 3.36879e-03, -6.02694e-05, 2.12558e-03, -2.50251e-03, 0.0, 0.0, 0.0),
    3: (-10755.2, -8.48082e-03, -9.08945e-03, 5.57279e-03, -5.21655e-03, 0.0, 0.0, 0.0),
    4: (-15929.6, 7.84874e-03, -1.24808e-02, 8.58581e-03, -3.0237e-03, 0.0, 0.0, 0.0),
    5: (4.10612, 2.93045e-02, 4.33748e-03, -5.64936e-03, 1.07016e-02, 0.0, 0.0, 0.0),
    6: (-1.69217, -5.14203e-02, -1.61437e-02, 2.83906e-04, 7.72158e-04, -8.85615e-04, -2.13268e-04, 6.08573e-05),
    7: (-0.734531, 1.85378e-02, -5.49788e-03, 1.37876e-04, 9.89693e-05, 6.08222e-05, 6.95766e-06, -3.81889e-06),
    8: (-119.382, -2.55418e-02, 3.88293e-03, -8.80418e-05, -1.42986e-05, -4.16478e-07, 8.13481e-08, -1.59776e-09),
    9: (-9.26066, -2.37298e-02, 2.48234e-03, -1.98307e-04, 9.87774e-06, 1.2324e-07, -4.0145e-08, -1.07759e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

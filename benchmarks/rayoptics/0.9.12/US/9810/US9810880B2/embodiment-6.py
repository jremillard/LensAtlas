"""US9810880B2/embodiment-6: miniature camera lens, 6 elements, 4.08 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.08 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.336, None),  # 1: stop
    (1.519, 0.591, (1.544, 55.9)),
    (7.267, 0.088, None),
    (-68.18, 0.25, (1.64, 23.3)),
    (4.254, 0.278, None),  # 5
    (3.858, 0.364, (1.544, 55.9)),
    (5.872, 0.218, None),
    (3.391, 0.24, (1.64, 23.3)),
    (3.029, 0.396, None),
    (222.798, 0.612, (1.544, 55.9)),  # 10
    (-1.541, 0.371, None),
    (-3.084, 0.4, (1.535, 55.7)),
    (1.916, 0.5, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.287, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15188, -9.6679e-03, 1.6873e-02, -4.7831e-02, 2.5111e-02, 1.2836e-02, -3.3418e-02, 0.0),
    3: (-63.393, -6.4892e-02, 7.8329e-03, 6.7093e-02, -1.6511e-01, 1.2721e-01, -3.8886e-02, 0.0),
    4: (-90.0, -1.1768e-01, 2.2029e-01, -1.5012e-01, 2.548e-02, 5.1443e-02, -1.2e-02, 0.0),
    5: (-33.925, 2.1468e-03, 1.4448e-01, -2.5858e-02, -1.0425e-01, 1.5274e-01, -2.1958e-02, 0.0),
    6: (-69.7, 2.4634e-02, -1.5553e-01, -8.7425e-03, 1.5148e-01, -2.6435e-01, 1.3853e-01, 0.0),
    7: (-45.581, -1.282e-01, 1.521e-01, -2.7536e-01, 1.1466e-01, 1.8983e-02, -1.863e-02, 0.0),
    8: (-33.429, -2.557e-01, 1.6329e-01, 5.0571e-02, -1.9794e-01, 1.387e-01, -1.6228e-02, -1.1271e-02),
    9: (-6.5828, -2.9537e-01, 1.5995e-01, 5.4378e-02, -1.9873e-01, 2.0274e-01, -9.3972e-02, 1.5854e-02),
    10: (-1.0602, -3.6923e-03, -1.3436e-01, 1.1893e-01, -9.762e-02, 6.3441e-02, -2.3262e-02, 3.3566e-03),
    11: (-9.5563, -1.3913e-01, 1.5681e-01, -1.7412e-01, 1.0823e-01, -3.4356e-02, 5.4822e-03, -3.5998e-04),
    12: (-35.361, -3.15e-01, 2.4774e-01, -1.5056e-01, 6.4983e-02, -1.6373e-02, 2.1403e-03, -1.1269e-04),
    13: (-16.052, -1.1497e-01, 6.3847e-02, -2.5398e-02, 6.2878e-03, -9.358e-04, 7.494e-05, -2.4296e-06),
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

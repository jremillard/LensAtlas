"""US9810880B2/embodiment-1: miniature camera lens, 6 elements, 4.08 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.08 / 2.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.567, 0.618, (1.53, 55.8)),  # 1
    (-100.0, 0.0, None),
    (0.0, 0.05, None),  # 3: stop
    (0.0, 0.25, (1.639, 23.5)),
    (3.259, 0.331, None),  # 5
    (8.145, 0.339, (1.53, 55.8)),
    (10.76, 0.169, None),
    (3.597, 0.24, (1.639, 23.5)),
    (2.944, 0.347, None),
    (10.985, 0.644, (1.53, 55.8)),  # 10
    (-1.651, 0.425, None),
    (-2.985, 0.4, (1.514, 56.8)),
    (1.887, 0.5, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.283, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.65214, -2.9943e-02, 1.7071e-02, -7.215e-02, 3.2508e-02, 1.2836e-02, -3.3418e-02, 0.0),
    2: (-4.8202, -2.9087e-02, 2.3928e-02, 3.9196e-02, -1.581e-01, 1.2721e-01, -3.8886e-02, 0.0),
    4: (0.0, -3.1167e-02, 1.096e-01, -6.0587e-02, -1.9148e-02, 5.1443e-02, -1.2e-02, 0.0),
    5: (-7.7242, 3.7693e-02, 1.4564e-02, 1.1583e-01, -1.8231e-01, 1.5274e-01, -2.1958e-02, 0.0),
    6: (-47.515, -5.7217e-02, -2.9651e-02, -1.5834e-01, 2.3416e-01, -2.6435e-01, 1.3853e-01, 0.0),
    7: (-1.0, -1.3872e-01, 1.6992e-01, -3.2366e-01, 1.4386e-01, 1.8983e-02, -1.863e-02, 0.0),
    8: (-33.429, -2.7479e-01, 2.4672e-01, 6.3285e-02, -5.0131e-01, 5.2265e-01, -2.0945e-01, 2.4245e-02),
    9: (-6.5823, -3.1051e-01, 2.1062e-01, 6.7819e-02, -3.3387e-01, 3.3373e-01, -1.4516e-01, 2.3333e-02),
    10: (-1.0602, -1.8342e-02, -1.4427e-01, 2.2131e-01, -2.1941e-01, 1.2721e-01, -3.9839e-02, 5.1074e-03),
    11: (-9.5568, -1.2858e-01, 1.2385e-01, -1.0559e-01, 5.8906e-02, -1.8975e-02, 3.4146e-03, -2.7398e-04),
    12: (-35.361, -3.7537e-01, 3.2483e-01, -2.0533e-01, 8.895e-02, -2.2591e-02, 3.0087e-03, -1.6283e-04),
    13: (-16.052, -1.1497e-01, 6.3847e-02, -2.5398e-02, 6.2878e-03, -9.358e-04, 7.494e-05, -2.4296e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

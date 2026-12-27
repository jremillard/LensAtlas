"""US12461342B2/table-11: miniature camera lens, 7 elements, 1.902 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.902 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.843, 0.8, (1.776, 49.6)),  # 1
    (3.547, 2.267, None),
    (-14.486, 0.8, (1.539, 56)),
    (4.45, 1.311, None),
    (-9.634, 1.214, (1.613, 26.9)),  # 5
    (-3.379, 0.98, None),
    (-4.037, 1.341, (1.558, 43)),
    (-3.026, 0.11, None),
    (0.0, 0.439, None),  # 9: stop
    (4.196, 1.815, (1.621, 63.9)),  # 10
    (-3.349, 0.148, None),
    (-3.819, 0.8, (1.655, 21)),
    (3.983, 0.341, None),
    (5.251, 2.456, (1.539, 56)),
    (-5.812, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.278, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.5653e-02, -2.2529e-03, 1.3183e-04, -2.7992e-06),
    4: (0.0, 2.0861e-02, -4.8537e-04, -2.582e-04, 0.0),
    5: (0.0, -3.7074e-03, 2.452e-03, -3.7487e-04, 0.0),
    6: (0.0, 1.0245e-02, 8.8298e-04, -2.4574e-04, 2.3174e-05),
    7: (0.0, 1.1974e-02, -4.1928e-03, -3.4026e-05, 5.3304e-05),
    8: (0.0, -7.8247e-04, -6.7484e-04, 1.3259e-04, 0.0),
    10: (0.0, -4.569e-03, 6.7139e-05, 3.9199e-04, -6.2293e-05),
    11: (0.0, -6.4148e-04, 3.4123e-03, -6.0173e-04, -8.7821e-06),
    12: (0.0, -4.447e-03, 5.3685e-03, -1.4911e-03, 9.0308e-06),
    13: (0.0, -7.1297e-03, 6.1769e-03, -1.4007e-03, 9.4811e-05),
    14: (-0.71251, -1.0628e-02, 4.2664e-03, -6.7759e-04, 3.4166e-05),
    15: (-3.3944, 1.0232e-03, 2.6126e-04, -9.8906e-05, 8.3689e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

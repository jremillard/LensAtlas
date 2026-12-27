"""US8537472B2/embodiment-8: miniature camera lens, 5 elements, 3.79 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.79 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.79755, 0.372, (1.535, 56.3)),
    (7.066, 0.806, None),
    (-3.3298, 0.403, (1.65, 21.4)),
    (31.9248, 0.052, None),  # 5
    (10.7868, 0.811, (1.535, 56.3)),
    (5.9857, 0.114, None),
    (4.2352, 0.945, (1.53, 55.8)),
    (-0.93697, 0.112, None),
    (10.9254, 0.592, (1.53, 55.8)),  # 10
    (0.84033, 0.8, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.94416, -3.2957e-02, -1.22638e-02, -8.96759e-02, 1.14255e-01, -1.19058e-01, -2.57504e-02),
    3: (-1.0, -3.347e-03, -5.3667e-03, -8.14445e-02, 1.17807e-01, -1.31257e-01, -7.23661e-03),
    4: (-1.30864, -9.79826e-02, -2.52656e-02, -5.15755e-02, 5.29263e-02, -5.93922e-02, -2.72078e-02),
    5: (-13.4346, -5.78006e-02, 5.06885e-03, 1.67625e-02, -1.39541e-02, 1.20192e-03, 1.46934e-03),
    6: (-17.5791, -5.63314e-02, -6.76234e-04, 1.8409e-02, -1.32336e-02, 3.29351e-03, 3.34021e-10),
    7: (-20.0, -9.2815e-02, -3.03641e-02, 1.17954e-02, -4.97812e-04, -3.00487e-04, 0.0),
    8: (-8.26463, -6.04822e-02, 4.73739e-03, -1.78551e-02, 1.53411e-02, -4.1943e-03, 3.8555e-04),
    9: (-3.7005, -4.94921e-02, 3.17806e-02, -1.18989e-02, 3.71143e-03, -3.61935e-04, -1.46163e-05),
    10: (-1.0, -5.58739e-02, 2.35022e-03, 1.55873e-03, -2.93231e-04, 7.59794e-05, -9.10208e-06),
    11: (-4.33575, -3.59784e-02, 7.05778e-03, -1.10303e-03, 9.88408e-05, -4.01241e-06, 1.07318e-08),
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

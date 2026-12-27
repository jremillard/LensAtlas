"""US10545315B2/embodiment-6: camera lens, 5 elements, 10.65 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.65 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.762, None),  # 1: stop
    (2.815, 1.444, (1.545, 56.1)),
    (-100.0, 0.127, None),
    (-11.298, 0.35, (1.65, 21.5)),
    (5.352, 0.5, None),  # 5
    (0.0, 0.522, None),
    (3.596, 1.147, (1.661, 20.3)),
    (21.072, 0.305, None),
    (-6.687, 0.35, (1.65, 21.5)),
    (100.0, 1.567, None),  # 10
    (-3.784, 0.369, (1.544, 56)),
    (-7.418, 1.41, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.576, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11423, -1.6866e-03, -2.7196e-04, 3.8999e-05, -1.1163e-04, 3.6237e-05, -4.8056e-06, 0.0),
    3: (-99.0, 8.0709e-03, -8.925e-03, 5.8174e-03, -2.2895e-03, 4.1122e-04, -2.6927e-05, 0.0),
    4: (26.036, 3.1773e-02, -1.5896e-02, 1.0151e-02, -4.0265e-03, 7.2383e-04, -4.38e-05, 0.0),
    5: (-8.307, 2.9646e-02, -5.1749e-03, 4.1801e-03, -1.077e-03, -2.0363e-04, 7.2916e-05, 0.0),
    7: (0.088027, -1.796e-02, 2.606e-03, -8.5209e-04, 1.3589e-03, -6.0964e-04, 7.1742e-05, 0.0),
    8: (71.458, -6.5719e-02, -5.7726e-04, 2.0246e-02, -1.1223e-02, 2.4997e-03, -2.0789e-04, 0.0),
    9: (-68.802, 6.0341e-03, 8.4751e-03, -2.0185e-02, 2.0883e-02, -1.3145e-02, 4.0944e-03, -4.826e-04),
    10: (-99.0, 1.0802e-01, -1.439e-03, -1.96e-02, 1.1567e-02, -6.0163e-03, 2.309e-03, -3.5758e-04),
    11: (-3.7126, 2.6427e-02, -1.3575e-02, 4.2795e-03, -1.0931e-03, 2.3963e-04, -3.5102e-05, 3.012e-06),
    12: (-99.0, -1.2072e-02, 5.8496e-03, -5.454e-03, 2.1381e-03, -4.3621e-04, 3.9671e-05, -6.3329e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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

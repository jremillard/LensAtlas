"""US12372742B2/table-2: miniature camera lens, 5 elements, 2.51 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.51 / 1.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.009123, None),  # 1: stop
    (13.899, 0.417, (1.545, 55.93)),
    (-3.122, 0.048, None),
    (2.037, 0.3, (1.64, 25.53)),
    (1.052, 0.168, None),  # 5
    (2.385, 0.739, (1.545, 55.93)),
    (-15.983, 0.219, None),
    (-2.571, 0.661, (1.545, 55.93)),
    (-0.747, 0.048, None),
    (1.608, 0.431, (1.636, 23.97)),  # 10
    (0.649, 0.82, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1000.0, 6.2783e-02, -1.8829e-01, 2.6886e-01, -5.9394e-01, 5.0925e-01, 3.1696e-01, -7.2147e-01),
    3: (-12.1837, 4.8012e-02, -2.1951e-01, -1.5985e-01, 3.9435e-01, -2.8561e-01, 2.2614e-01, -3.4762e-01),
    4: (4.1093, -3.7127e-01, 2.3689e-01, -6.1864e-01, -1.6241e-01, 9.9785e-01, -7.0288e-01, -2.9679e-01),
    5: (-6.6654, -5.9313e-02, 4.7489e-02, -3.7619e-01, 2.7719e-01, 1.7441e-01, -2.6501e-01, 8.2874e-02),
    6: (-8.7159, -2.1985e-01, 3.2653e-01, -7.0086e-01, 3.818e-01, 6.5082e-01, -8.0826e-01, 2.4278e-01),
    7: (144.0256, -1.2644e-01, 9.7946e-03, -4.4691e-02, 4.0122e-02, 8.2771e-03, -1.8617e-02, 2.9867e-03),
    8: (2.5682, 1.0996e-01, -4.8356e-02, 1.60366e-01, -1.8876e-02, -1.2348e-01, 9.0242e-02, -2.1497e-02),
    9: (-3.6062, -1.1304e-01, 9.3071e-02, 3.3318e-02, -9.689e-03, 5.534e-02, -6.6785e-02, 1.8646e-02),
    10: (-5.303, -8.854e-02, -3.4784e-02, 4.2089e-02, -1.1689e-02, -1.3645e-02, 1.1041e-02, -2.2954e-03),
    11: (-4.1422, -6.193e-02, -1.1321e-02, 2.6973e-02, -1.8368e-02, 6.7464e-03, -1.2739e-03, 9.4602e-05),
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

"""US8456758B1/embodiment-8: miniature camera lens, 5 elements, 3.74 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.74511, 0.611, (1.53, 55.8)),
    (-7.7737, 0.114, None),
    (-3.0753, 0.233, (1.64, 23.3)),
    (-10.929, 0.28, None),  # 5
    (-7.7326, 0.241, (1.53, 55.8)),
    (-18.856, 0.393, None),
    (-2.96227, 0.524, (1.53, 55.8)),
    (-1.42134, 0.162, None),
    (2.6821, 0.836, (1.53, 55.8)),  # 10
    (1.06605, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.36266, 1.92062e-02, -7.50533e-02, 1.51423e-01, -2.98355e-01, 0.0, 0.0, 0.0),
    3: (1.0, -9.86153e-02, -2.45255e-01, 2.34786e-01, -2.40437e-01, 0.0, 0.0, 0.0),
    4: (-21.6601, -1.3578e-01, -2.84536e-02, 2.27791e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, 9.37126e-04, 4.29392e-02, -3.15188e-02, 2.34781e-03, 0.0, 0.0, 0.0),
    6: (-1.59522, -1.00356e-01, 1.77829e-02, 7.04923e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.714848, -2.4407e-02, -1.90875e-02, 2.15901e-02, 4.50515e-02, 0.0, 0.0, 0.0),
    8: (1.0, 2.0309e-01, -1.8947e-01, 1.13542e-01, -5.3648e-02, 1.13463e-02, 0.0, 0.0),
    9: (-1.70698, 8.58505e-02, -2.06838e-03, 3.37376e-03, -1.12385e-02, 7.85393e-03, -2.71094e-03, 3.0558e-04),
    10: (-18.48, -1.19138e-01, 6.03943e-02, -1.36419e-02, 1.63544e-03, -1.01775e-04, 1.97813e-06, 0.0),
    11: (-4.81347, -6.17602e-02, 2.31699e-02, -5.30315e-03, 6.66135e-04, -3.69324e-05, 3.58619e-07, 0.0),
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

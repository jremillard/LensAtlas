"""US10306031B2/embodiment-2: miniature camera lens, 4 elements, 8.41 mm, f/2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.41 / 2.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.441, None),  # 1: stop
    (2.424, 1.265, (1.545, 56)),
    (24.69, 0.365, None),
    (200.0, 0.35, (1.671, 19.3)),
    (2.061, 0.221, None),  # 5
    (2.02, 0.983, (1.65, 21.5)),
    (8.106, 0.6, None),
    (-2.407, 0.931, (1.614, 26)),
    (-3.522, 3.4, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.37659, -9.3697e-04, 8.4716e-04, -3.6074e-03, 1.1683e-03, -3.1832e-04, 0.0, 0.0),
    3: (45.53, 3.927e-02, -3.3258e-02, -9.9979e-04, 3.0156e-03, -4.9592e-04, 0.0, 0.0),
    4: (-90.0, 7.9648e-02, -6.511e-02, 3.7244e-02, -1.1822e-02, 1.7791e-03, 0.0, 0.0),
    5: (-5.6892, 7.4676e-03, -3.7618e-03, 3.6513e-03, 1.687e-02, -5.6791e-03, 0.0, 0.0),
    6: (-0.45302, -9.7991e-02, 4.13e-02, -2.8623e-02, 1.3362e-02, 4.644e-03, -3.7447e-03, 0.0),
    7: (20.334, 1.9059e-02, 1.3411e-02, -2.8368e-02, 3.5898e-02, -1.4971e-02, 1.996e-03, 0.0),
    8: (0.36062, 1.6653e-02, -7.0089e-03, 3.1175e-02, -4.9174e-02, 4.3041e-02, -1.8099e-02, 3.2108e-03),
    9: (1.1439, 3.8496e-03, -3.3796e-03, -3.1104e-03, 6.9763e-03, -5.4655e-03, 1.8702e-03, -2.4113e-04),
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

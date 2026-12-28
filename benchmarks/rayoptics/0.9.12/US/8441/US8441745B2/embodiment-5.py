"""US8441745B2/embodiment-5: miniature camera lens, 4 elements, 1.31 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.31 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.6529, 0.644, (1.544, 55.9)),  # 1
    (6.258, 0.367, None),
    (0.0, 0.055, None),  # 3: stop
    (-0.93513, 0.365, (1.544, 55.9)),
    (-0.98513, 0.035, None),  # 5
    (1.21456, 0.787, (1.544, 55.9)),
    (-0.52064, 0.176, None),
    (-0.3178, 0.276, (1.65, 21.4)),
    (-0.66379, 0.4, None),
    (0.0, 0.4, (1.516, 64.1)),  # 10
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 3.4029e-01, -2.67343e-01, 1.76741e-01, -4.85097e-02, 0.0, 0.0),
    2: (-36.7935, 9.61744e-01, -1.618e+00, 4.1807e+00, -6.61421e+00, 0.0, 0.0),
    4: (2.7898, 2.0382e-02, -3.91866e+00, 6.74814e+01, -5.82105e+02, 5.17264e-06, 2.10649e-06),
    5: (1.83351, -1.68158e+00, 1.35945e+01, -5.04388e+01, 5.96977e+01, 2.04408e-06, 2.10756e-06),
    6: (-39.5469, 4.92033e-01, -5.66676e-01, 8.23936e-01, -2.48604e-01, 0.0, 0.0),
    7: (-3.18456, -7.80398e-01, 1.6281e+00, -5.90968e-01, 9.34098e-01, 0.0, 0.0),
    8: (-2.03504, 6.1285e-01, -8.22225e-01, 1.10562e+00, -7.29867e-01, 0.0, 0.0),
    9: (-2.57273, 1.11177e+00, -1.22492e+00, 7.40234e-01, -2.51425e-01, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

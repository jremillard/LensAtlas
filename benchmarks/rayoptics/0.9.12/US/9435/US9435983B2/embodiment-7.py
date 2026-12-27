"""US9435983B2/embodiment-7: miniature camera lens, 6 elements, 4.17 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.17 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.41, None),  # 1: stop
    (1.795, 0.733, (1.544, 55.9)),
    (20.11, 0.087, None),
    (2.956, 0.25, (1.639, 23.5)),
    (1.669, 0.405, None),  # 5
    (5.382, 0.539, (1.544, 55.9)),
    (-10.859, 0.182, None),
    (-2.094, 0.504, (1.639, 23.5)),
    (-3.705, 0.06, None),
    (2.364, 0.386, (1.544, 55.9)),  # 10
    (3.462, 0.268, None),
    (2.237, 0.611, (1.544, 55.9)),
    (1.47, -0.25, None),
    (0.0, 0.75, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.037666, -2.8381e-03, 3.6477e-03, -9.8763e-04, -1.1899e-02, 1.4694e-02, -6.256e-03, 0.0),
    3: (76.949, -1.5721e-01, 3.9997e-01, -5.7563e-01, 4.8679e-01, -2.2892e-01, 4.3869e-02, 0.0),
    4: (-42.606, -1.6608e-01, 4.1811e-01, -5.7767e-01, 4.9992e-01, -2.4861e-01, 5.241e-02, 0.0),
    5: (-15.588, 1.149e-01, -2.0761e-01, 4.2517e-01, -4.8247e-01, 2.9499e-01, -7.0579e-02, 0.0),
    6: (-68.478, -1.6509e-02, -5.8234e-02, 6.0377e-02, -1.0158e-01, 7.6362e-02, -1.7124e-02, 0.0),
    7: (46.871, -7.6266e-02, -4.8222e-03, 8.8906e-02, -3.2766e-01, 4.3738e-01, -2.5337e-01, 5.2432e-02),
    8: (-0.11789, -2.6867e-02, 1.6139e-01, -2.6916e-01, 2.6023e-01, -1.0677e-01, 9.2343e-03, 0.0),
    9: (-4.264, -1.7101e-01, 2.4727e-01, -2.5469e-01, 1.8406e-01, -6.9722e-02, 1.0126e-02, 0.0),
    10: (-9.3413, -3.5494e-02, 2.8151e-02, -7.8851e-02, 4.8697e-02, -1.6553e-02, 2.5015e-03, 0.0),
    11: (-9.944, -4.8246e-03, -6.2018e-03, -1.8615e-02, 9.7038e-03, -1.5638e-03, 7.2802e-05, 0.0),
    12: (-1.0562, -3.6435e-01, 1.7797e-01, -5.0294e-02, 1.0717e-02, -1.7844e-03, 1.9184e-04, -9.1871e-06),
    13: (-1.2539, -2.9239e-01, 1.6716e-01, -7.4263e-02, 2.244e-02, -4.1697e-03, 4.2226e-04, -1.7638e-05),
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

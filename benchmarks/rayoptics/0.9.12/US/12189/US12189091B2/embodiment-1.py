"""US12189091B2/embodiment-1: miniature camera lens, 7 elements, 2.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.01 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.802, 0.823, (1.773, 49.6)),  # 1
    (3.541, 1.325, None),
    (3.396, 0.59, (1.544, 56)),
    (1.839, 1.279, None),
    (23.556, 2.753, (1.636, 24)),  # 5
    (-14.933, 0.168, None),
    (0.0, -0.022, None),  # 7: stop
    (2.643, 1.103, (1.544, 56)),
    (-1.938, 0.036, None),
    (-13.081, 0.388, (1.636, 24)),  # 10
    (1.899, 0.198, None),
    (5.342, 1.629, (1.729, 54.7)),
    (-3.474, 0.89, None),
    (19.944, 0.756, (1.636, 24)),
    (2.412, 0.467, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-4.6287, -3.5708e-03, -3.9805e-05, -1.3563e-05, 2.7907e-06, -4.8223e-08, -7.0445e-09, -2.2455e-10),
    4: (-1.0475, -3.6519e-03, 3.7466e-03, -1.4827e-03, 4.7678e-04, -5.0216e-05, -1.7204e-05, 3.9686e-06),
    5: (114.29, -3.6943e-03, 1.9096e-04, 1.9494e-04, 1.9494e-04, -2.2448e-05, 3.5509e-06, -2.63e-07),
    6: (14.317, -4.1687e-02, 5.1585e-02, -3.1515e-02, 1.4097e-02, -3.7055e-03, 2.5455e-03, -3.8611e-04),
    8: (-9.8409, 6.7118e-03, 1.8092e-02, -1.5556e-02, -1.753e-03, 6.8534e-03, 5.0094e-04, -1.1059e-03),
    9: (-6.09, -3.5605e-02, -4.1803e-02, 3.8691e-02, -8.1102e-03, -3.3662e-03, 2.9552e-04, 1.2419e-03),
    10: (85.511, -9.1372e-02, 2.8896e-02, -6.7686e-03, 3.4699e-03, -1.7549e-04, 1.9345e-04, 1.1724e-04),
    11: (-9.5454, 2.1798e-05, 4.2481e-03, -6.6301e-04, -1.2962e-04, 4.8303e-05, 3.3059e-05, -9.7862e-06),
    14: (-1084.9, -5.9878e-02, 4.914e-03, -3.4628e-04, -4.2526e-04, 2.9889e-05, 2.0087e-05, -5.1272e-06),
    15: (-9.9502, -2.034e-02, 2.549e-03, -2.4711e-04, -9.2626e-07, 3.3331e-07, 1.336e-07, -1.571e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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

"""US10031317B2/embodiment-8: miniature camera lens, 3 elements, 3.99 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.99 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.37, None),  # 1: stop
    (1.046, 0.549, (1.544, 55.9)),
    (-11.416, 0.083, None),
    (-9.989, 0.623, (1.639, 23.5)),
    (1.64, 1.159, None),  # 5
    (-2.348, 0.505, (1.639, 23.5)),
    (-3.593, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.98183, 3.9497e-02, 3.3371e-01, -1.0291e+00, 1.6446e+00, -8.851e-01, 0.0),
    3: (41.673, 9.6055e-02, 5.1733e-02, -1.4696e-01, 7.7619e-01, -9.5869e-01, 0.0),
    4: (31.824, 1.6607e-01, 1.2189e-01, -3.876e-01, 9.253e-01, -1.1126e+00, 0.0),
    5: (-89.88, 2.6107e+00, -2.1137e+01, 1.473e+02, -5.9323e+02, 1.2666e+03, -1.0836e+03),
    6: (0.63861, 5.7408e-02, -1.3229e+00, 4.1269e+00, -7.1585e+00, 6.9024e+00, -2.6428e+00),
    7: (-5.7821, 4.4694e-03, -7.1468e-01, 1.4575e+00, -1.6358e+00, 9.5921e-01, -2.1527e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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

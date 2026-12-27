"""US9958641B2/embodiment-3: miniature camera lens, 4 elements, 3.38 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.38 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.76523035, 4.784, (1.565, 58)),  # 1
    (3.897367792, 15.807, None),
    (0.0, -0.879, None),  # 3: stop
    (7.126055808, 5.979, (1.565, 58)),
    (-6.802855023, 0.05, None),  # 5
    (6.670417053, 2.489, (1.565, 58)),
    (-6.513825093, 0.074, None),
    (-4.973689449, 3.07, (1.661, 20.4)),
    (15.58116466, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 0.577, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3478078, 6.494523e-05, -1.398242e-06, 3.992733e-08, -3.401221e-10),
    2: (-1.027098, 1.649261e-03, 2.168277e-05, 2.002647e-07, 9.606331e-08),
    4: (0.06999876, -4.565849e-04, -1.952807e-05, 3.868102e-07, -3.447688e-08),
    5: (-2.548024, 1.471902e-04, -4.299375e-05, 2.917163e-06, -7.07723e-08),
    6: (-4.710817, 7.707558e-04, -1.205195e-04, -8.300287e-06, 5.25771e-07),
    7: (-4.847408, -5.351266e-04, 9.77722e-06, -5.936044e-06, 2.881147e-07),
    8: (-7.323635, 2.098474e-03, -9.231357e-05, 3.058575e-06, -1.312267e-07),
    9: (15.53616, 1.182229e-02, -5.221428e-04, 4.642373e-05, -6.683008e-06),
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

"""US9989739B2/table-24: camera lens, 7 elements, 3.454 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.454 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.67274538, 2.461, (1.801, 34.97)),  # 1
    (9.699015657, 6.857, None),
    (-24.7692235, 2.237, (1.565, 58)),
    (6.483797176, 2.446, None),
    (20.48291569, 15.825, (1.893, 20.4)),  # 5
    (-38.91762965, 1.169, None),
    (0.0, -0.854, None),  # 7: stop
    (7.973023232, 2.525, (1.497, 81.61)),
    (-19.23273402, 2.342, None),
    (-11.26351416, 0.491, (2.003, 19.32)),  # 10
    (58.31178541, 0.407, None),
    (36.01747345, 3.923, (1.565, 58)),
    (-9.748388134, 0.05, None),
    (7.000754553, 6.159, (1.565, 58)),
    (15.63425933, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.671, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.332773, -1.349406e-06, 4.098697e-07, 3.9784e-09, -4.187095e-11),
    4: (-1.861082, 6.225339e-04, -4.10962e-07, 2.064657e-08, 3.240164e-09),
    12: (-20.0329, -1.286089e-04, -5.566681e-05, 1.427094e-06, -5.258126e-08),
    13: (-7.423809, -1.331489e-03, 3.511665e-06, 1.025195e-07, -1.188508e-08),
    14: (-0.724061, -3.598437e-04, 2.172751e-06, 1.033355e-07, -9.549427e-10),
    15: (2.965283, 7.250703e-04, -1.00539e-05, -5.84064e-07, 3.272168e-08),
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

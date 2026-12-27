"""US8576497B2/embodiment-4: miniature camera lens, 5 elements, 5.1 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.1 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.0554, 1.085, (1.544, 55.9)),  # 1
    (1.70373, 1.973, None),
    (38.0089, 1.11, (1.544, 55.9)),
    (-5.2624, -0.313, None),
    (0.0, 0.373, None),  # 5: stop
    (3.4125, 1.489, (1.544, 55.9)),
    (-24.9256, 0.412, None),
    (20.4446, 0.733, (1.65, 21.4)),
    (3.0828, 0.2, None),
    (8.3967, 0.699, (1.544, 55.9)),  # 10
    (-6.3033, 3.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 2.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.12882, 2.47473e-03, -1.20552e-03, 6.89489e-05, -1.30263e-06, 0.0, 0.0),
    2: (-0.767808, 2.8129e-02, 8.97961e-04, 1.59079e-04, -1.39021e-04, 0.0, 0.0),
    3: (0.0, 9.58911e-03, -1.42805e-04, -1.74183e-04, 0.0, 0.0, 0.0),
    4: (3.06084, -1.49204e-03, 1.09513e-03, -3.46372e-04, 4.12714e-05, 0.0, 0.0),
    6: (-0.466696, -2.96195e-03, 7.00515e-04, -9.1361e-05, 5.68212e-05, 0.0, 0.0),
    7: (58.4307, -8.98662e-03, -1.14849e-04, 2.07391e-04, 7.1145e-05, 0.0, 0.0),
    8: (38.9361, -4.06137e-02, 7.08779e-03, -7.27012e-04, 0.0, 0.0, 0.0),
    9: (-6.94304, -1.08868e-02, 1.58815e-03, 8.28869e-04, -1.1309e-04, 0.0, 0.0),
    10: (-1.0, 1.61698e-02, 7.42477e-04, 3.30417e-04, -8.77015e-05, 5.18612e-06, -1.3117e-06),
    11: (-32.2847, 1.03395e-02, 9.71085e-03, -1.31574e-03, 2.47054e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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

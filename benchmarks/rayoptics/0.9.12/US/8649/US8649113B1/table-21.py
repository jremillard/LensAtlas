"""US8649113B1/table-21: miniature camera lens, 5 elements, 1.94 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.94 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.205, 0.22, (1.64, 23.3)),  # 1
    (0.855, 0.102, None),
    (0.0, -0.052, None),  # 3: stop
    (0.787, 0.427, (1.544, 55.9)),
    (8.796, 0.075, None),  # 5
    (-37.866, 0.22, (1.64, 23.3)),
    (2.769, 0.067, None),
    (-14.073, 0.839, (1.544, 55.9)),
    (-0.524, 0.03, None),
    (2.002, 0.293, (1.535, 56.3)),  # 10
    (0.426, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.181, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.1999, 1.4476e-01, 8.7427e-01, -2.6715e+00, 3.2635e+00, -7.5683e-01, 0.0, 0.0),
    2: (-9.3781, 1.6393e-01, -2.5634e-01, 8.2233e+00, -4.876e+01, 9.9756e+01, 0.0, 0.0),
    4: (-6.7772, 1.0233e-01, 5.4533e-01, -3.7887e+00, 5.0232e+00, 0.0, 0.0, 0.0),
    5: (-18.332, -1.0271e+00, -9.219e-01, -3.9733e+00, 1.1406e+01, 0.0, 0.0, 0.0),
    6: (-30.0, -1.8566e+00, 2.2045e+00, -2.5116e+01, 9.8778e+01, -1.1523e+02, 0.0, 0.0),
    7: (2.9774, -8.0954e-01, 8.9712e-01, -9.2049e-01, -1.5434e+00, -2.8535e-08, 0.0, 0.0),
    8: (3.0, 1.6889e-01, -1.7069e+00, 7.2697e+00, -2.2354e+01, 3.6842e+01, -3.8397e+01, 1.6931e+01),
    9: (-3.5481, -4.0832e-01, 5.7765e-02, 1.3777e+00, -2.0993e+00, 8.0423e-01, 3.9466e+00, -3.7735e+00),
    10: (-2.4199, -1.2271e+00, 1.5957e+00, -1.7041e+00, 1.5153e+00, -8.0464e-01, 2.1331e-01, -2.5195e-02),
    11: (-4.0803, -5.8916e-01, 8.8795e-01, -1.0309e+00, 7.5848e-01, -3.4638e-01, 8.8983e-02, -9.8197e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

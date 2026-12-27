"""US9207435B2/embodiment-11: miniature camera lens, 5 elements, 3.76 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.76 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.782, 0.489, (1.548, 45.7)),  # 1
    (-5.687, -0.076, None),
    (0.0, 0.146, None),  # 3: stop
    (-2.254, 0.265, (1.65, 21.4)),
    (-17.24, 0.145, None),  # 5
    (1.479, 0.272, (1.65, 21.4)),
    (1.526, 0.588, None),
    (7.93, 0.425, (1.544, 55.9)),
    (13.292, 0.522, None),
    (1.86, 0.687, (1.544, 55.9)),  # 10
    (1.384, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.9715, -3.7698e-03, -2.5351e-02, -2.2333e-01, 1.3933e-01, -1.8116e-01, 1.6236e-01),
    2: (-1.0, -1.2176e-01, -1.4762e-01, 7.6119e-01, -1.2957e+00, 8.5911e-01, -1.1867e-01),
    4: (-10.416, 1.3986e-01, -1.2238e-01, 4.5795e-01, -4.6177e-01, 1.9351e-01, 0.0),
    5: (10.0, 1.962e-01, -9.4454e-02, 1.8698e-01, -3.5494e-01, 2.1835e-01, 0.0),
    6: (-1.4067, -1.6209e-01, 1.6884e-01, -2.4027e-01, 2.5213e-01, -1.2596e-01, 0.0),
    7: (-2.2337, -5.4191e-02, 3.3702e-02, -1.1557e-02, 1.0388e-02, 2.0149e-02, -1.7346e-02),
    8: (-1.0, -5.4528e-02, 3.598e-02, -5.9411e-02, 6.5311e-02, -4.7776e-02, 1.2861e-02),
    9: (10.0, -1.4685e-01, 1.0683e-01, -4.0944e-02, 6.9281e-03, 1.0756e-05, -2.5244e-04),
    10: (-0.74867, -2.5197e-01, 1.8688e-02, 2.0396e-02, -4.0643e-03, -2.2322e-04, 6.7106e-05),
    11: (-1.191, -1.9585e-01, 6.5425e-02, -1.8482e-02, 3.4962e-03, -3.7876e-04, 1.7237e-05),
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

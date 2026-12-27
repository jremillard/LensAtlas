"""US9030761B2/embodiment-3: miniature camera lens, 3 elements, 3.07 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.07 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.043, None),  # 1: stop
    (1.947, 0.994, (1.607, 26.6)),
    (4.571, 0.246, None),
    (-1.785, 0.575, (1.544, 55.9)),
    (-1.247, 0.09, None),  # 5
    (0.973, 0.35, (1.535, 55.7)),
    (0.792, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2689, -9.1085e-02, 1.3762e+00, -8.7212e+00, 2.5701e+01, -3.5436e+01, 3.2095e+01, -2.228e+01),
    3: (0.90875, 4.7385e-01, -1.7302e+00, 4.9195e+00, -1.1181e+01, 1.7645e+01, -1.6183e+01, 6.3018e+00),
    4: (-17.506, 4.8269e-01, 1.3122e-01, -2.8507e+00, 7.1847e+00, -9.4427e+00, 6.5442e+00, -1.9115e+00),
    5: (-0.23104, 4.4701e-01, -1.8062e-01, 1.8746e-02, 2.5299e-01, -3.633e-01, 1.859e-01, -3.1598e-02),
    6: (-1.7532, -1.278e-01, 4.8297e-02, -9.7496e-03, 9.5767e-04, 1.4877e-04, -5.8714e-05, 4.697e-06),
    7: (-3.1769, -1.9919e-02, -1.9048e-02, 1.4407e-02, -4.8822e-03, 1.0623e-03, -1.3584e-04, 7.1404e-06),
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

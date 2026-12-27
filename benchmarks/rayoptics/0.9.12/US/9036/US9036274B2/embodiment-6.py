"""US9036274B2/embodiment-6: miniature camera lens, 5 elements, 2.25 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.25 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.138, None),  # 1: stop
    (1.104, 0.364, (1.535, 56.3)),
    (3.045, 0.104, None),
    (2.239, 0.22, (1.634, 23.8)),
    (1.393, 0.137, None),  # 5
    (-13.277, 0.459, (1.535, 56.3)),
    (-0.88, 0.166, None),
    (-0.477, 0.24, (1.614, 25.6)),
    (-0.654, 0.031, None),
    (0.824, 0.32, (1.535, 56.3)),  # 10
    (0.629, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.09522, 1.6757e-02, 5.8194e-01, -1.7628e+00, 3.6383e+00, -9.2056e-01, -3.7861e-01, -8.7456e-01),
    3: (-76.454, -1.7299e-01, 1.6672e-01, 6.9807e-01, -5.8876e+00, 4.3154e+00, -4.2399e+00, 0.0),
    4: (-36.17, -8.9992e-01, -3.0767e-01, 1.557e+00, -6.6527e+00, -3.9434e+00, 2.0224e+00, 0.0),
    5: (-3.2324, -7.7072e-01, 3.9234e-01, -2.7935e-01, -1.0855e+00, -2.2411e+00, 5.61e+00, 0.0),
    6: (-90.0, -1.5682e-01, -4.6353e-01, -5.7721e-05, 1.2118e+00, 1.0797e+00, -1.9151e+00, 0.0),
    7: (-0.11168, -1.8683e-01, 4.3304e-01, -7.846e-01, 9.8774e-01, 4.1051e+00, -1.5666e+00, 0.0),
    8: (-2.613, -4.0075e-01, -5.3401e-01, 1.8219e+00, -9.8102e-01, 1.6827e+00, 2.4086e+00, -4.7366e+00),
    9: (-0.84914, 6.2296e-01, -8.3557e-01, 3.2282e-01, 7.1473e-01, 1.6955e-01, -1.8946e-01, 1.4139e-01),
    10: (-7.4712, -5.0002e-01, 1.0264e-01, -1.2139e-01, 1.7179e-02, 1.1484e-01, 1.7433e-01, -1.4391e-01),
    11: (-4.6025, -3.4424e-01, 1.4975e-01, -6.5869e-02, 7.9187e-03, 3.9141e-03, 6.8404e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

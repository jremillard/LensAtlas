"""US10203486B2/embodiment-4: miniature camera lens, 6 elements, 3.648 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.648 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.07004023, 2.058, (1.544, 55.96)),  # 1
    (3.896900639, 5.781, None),
    (-25.71255236, 12.374, (1.643, 22.47)),
    (-36.40204832, 0.533, None),
    (24.28424239, 3.718, (1.515, 56.55)),  # 5
    (-8.206970254, 1.285, None),
    (0.0, 0.593, None),  # 7: stop
    (13.04415561, 3.218, (1.544, 55.96)),
    (-6.573676625, 0.533, None),
    (-18.51981084, 1.067, (1.643, 22.47)),  # 10
    (3.835952526, 0.686, None),
    (5.607313799, 3.857, (1.544, 55.96)),
    (-18.81189917, 2.133, None),
    (0.0, 1.067, (1.517, 64.13)),
    (0.0, 1.063, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-84.74711, 1.047757e-05, -1.208722e-07, -4.31422e-10),
    2: (-0.5083724, -6.054211e-04, 8.785262e-06, -2.152303e-07),
    3: (5.615914, -5.135931e-04, -4.440524e-07, 1.996535e-07),
    4: (-10.28164, 3.48009e-04, 2.294263e-05, -4.385769e-07),
    5: (-26.61387, 9.780979e-04, 1.268309e-05, -1.871171e-07),
    6: (-6.200252, -5.372902e-04, 1.821859e-05, 1.48827e-07),
    8: (-13.76108, 3.784874e-05, -7.383853e-05, 5.079148e-07),
    9: (-6.85713, -2.169339e-03, 5.051261e-05, -2.852759e-07),
    10: (-71.19537, -3.096646e-03, 1.574437e-04, -9.783587e-07),
    11: (-0.5402038, -3.801643e-03, 8.539867e-06, -4.364404e-07),
    12: (-0.01186561, -1.669871e-04, -2.357106e-05, 5.942806e-07),
    13: (-75.58545, -1.252394e-03, 1.398975e-04, 5.564853e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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

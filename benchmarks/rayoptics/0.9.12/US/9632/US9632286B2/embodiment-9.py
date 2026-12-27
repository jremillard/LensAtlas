"""US9632286B2/embodiment-9: miniature camera lens, 4 elements, 2.658 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 2.658 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05143, None),  # 1: stop
    (1.65239, 0.68458, (1.535, 56.07)),
    (-38.0, 0.16959, None),
    (38.0, 0.31241, (1.642, 22.46)),
    (4.76679, 0.18447, None),  # 5
    (-1.4738, 0.59547, (1.544, 56.09)),
    (-0.77811, 0.09113, None),
    (1.76915, 0.49377, (1.544, 56.09)),
    (0.77444, 0.31077, None),
    (0.0, 0.22, (1.517, 64.13)),  # 10
    (0.0, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-24.51847, 5.357718e-01, -1.337213e+00, 2.01644e+00, -1.621273e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.301155e-01, -1.556627e-01, -5.827581e-02, 7.062539e-01, -6.228354e-01, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -4.038124e-01, -1.313895e+00, 1.823657e+00, 2.441617e+00, -5.033891e+00, 2.303746e+00, 0.0, 0.0, 0.0),
    5: (-0.191248, 2.163507e-01, -1.752983e+00, 3.843413e+00, -5.853929e+00, 5.548436e+00, -2.148259e+00, 0.0, 0.0, 0.0),
    6: (0.0, 8.85514e-01, -1.773162e+00, 3.390439e+00, -6.714037e+00, 7.547366e+00, -3.144088e+00, 0.0, 0.0, 0.0),
    7: (-3.526982, 1.23406e-03, -5.269971e-01, -5.495531e-01, 9.781331e+00, -2.840579e+01, 4.07877e+01, -3.190778e+01, 1.30054e+01, -2.170436e+00),
    8: (0.0, 5.394487e-02, -2.206892e+00, 6.278603e+00, -1.019416e+01, 1.04482e+01, -6.852117e+00, 2.795951e+00, -6.482533e-01, 6.530804e-02),
    9: (-2.320668, -4.924869e-01, 5.495448e-01, -4.08471e-01, 1.733107e-01, -3.159451e-02, -3.265385e-03, 2.298764e-03, -2.724686e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

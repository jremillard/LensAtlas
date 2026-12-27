"""US9316809B2/embodiment-8: miniature camera lens, 4 elements, 2.86 mm, f/2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.86 / 2.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.194, 0.407, (1.544, 55.9)),  # 1
    (100.0, -0.009, None),
    (0.0, 0.239, None),  # 3: stop
    (-1.403, 0.279, (1.634, 23.8)),
    (-2.642, 0.63, None),  # 5
    (-1.272, 0.234, (1.583, 30.2)),
    (-6.187, 0.05, None),
    (0.751, 0.869, (1.544, 55.9)),
    (1.193, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2085, 6.4882e-02, 3.3052e-02, -3.5867e-01, -2.2921e-01, 2.852e-01, -1.6885e+00, -7.6881e+00),
    2: (1.0, 2.4474e-02, -2.371e+00, 1.4707e+01, -4.989e+01, 5.8625e+01, -1.0796e-01, 2.193e-02),
    4: (-8.116, -4.5499e-02, -2.3708e-02, -7.8064e-01, -3.2891e+00, 2.5096e+01, -4.1574e+01, 1.5163e-01),
    5: (-51.158, 2.0764e-01, 6.299e-02, 2.0278e-01, -2.8328e-01, -1.3547e-01, 1.0972e+00, 1.113e-01),
    6: (-32.927, 3.3238e-01, -1.7401e-01, -1.2819e+00, 3.713e+00, -4.7233e+00, 2.9299e+00, -7.3617e-01),
    7: (-1.0, -7.3527e-02, 6.3345e-01, -1.8029e+00, 2.812e+00, -2.4759e+00, 1.1265e+00, -2.0798e-01),
    8: (-7.0885, -1.1193e-02, -1.9421e-01, 2.6267e-01, -1.6766e-01, 5.9361e-02, -1.1091e-02, 8.5024e-04),
    9: (-2.7855, -1.2426e-01, 5.0701e-02, -1.0981e-02, 6.5719e-04, -7.5114e-06, 4.5039e-05, -6.5822e-06),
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

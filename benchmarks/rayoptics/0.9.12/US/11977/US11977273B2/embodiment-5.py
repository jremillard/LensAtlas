"""US11977273B2/embodiment-5: miniature camera lens, 3 elements, 1.22 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.22 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.049, None),  # 1: stop
    (0.638, 0.241, (1.544, 56)),
    (8.318, 0.153, None),
    (-0.283, 0.138, (1.643, 22.5)),
    (-0.299, 0.025, None),  # 5
    (2.373, 0.237, (1.544, 56)),
    (1.502, 0.634, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3259, 8.477e-01, 4.296e+01, -1.1677e+03, 7.8794e+03, 8.0877e+04, -1.719e+06, 7.9675e+06),
    3: (486.45, -2.3605e+00, -2.5585e+01, -1.5862e+02, 2.2662e+03, 5.8761e+03, -1.757e+04, -6.27e+05),
    4: (-0.52581, -7.251e-01, 4.4675e+01, 1.0083e+03, -1.009e+03, -1.09e+05, 7.473e+05, -1.473e+06),
    5: (-2.9699, -6.5713e+00, 5.1545e+01, 3.2966e+02, 1.2557e+03, -1.862e+04, -7.172e+04, 4.8428e+05),
    6: (12.916, -8.3139e-01, 2.9802e+00, -1.0549e+01, -8.5934e+00, 3.8486e+01, 2.9541e+02, -6.4886e+02),
    7: (-47.695, -1.8677e+00, 1.0621e+01, -4.1973e+01, 7.0757e+01, 6.7321e+01, -4.8144e+02, 5.7539e+02),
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
# From surface 7, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

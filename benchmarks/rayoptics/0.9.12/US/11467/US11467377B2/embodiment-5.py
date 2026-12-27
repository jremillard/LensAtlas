"""US11467377B2/embodiment-5: miniature camera lens, 4 elements, 1.209 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (0.76460811, 0.248, (1.535, 56.27)),
    (31.40050163, 0.025, None),
    (0.0, 0.109, None),
    (-1.078536244, 0.246, (1.535, 56.27)),  # 5
    (-0.424438702, 0.074, None),
    (-0.233114515, 0.17, (1.642, 22.46)),
    (-0.354515302, 0.025, None),
    (0.498547641, 0.17, (1.642, 22.46)),
    (0.427714363, 0.193, None),  # 10
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.550487, 1.289244e-01, 8.995393e+00, -3.159649e+02, 5.518384e+03, -5.65907e+04, 3.105895e+05, -7.243784e+05),
    3: (-5.589746, -7.337918e-01, 6.236999e+00, -2.34246e+02, 3.125346e+03, -2.446544e+04, 1.020548e+05, -2.311911e+05),
    5: (-2.543466, -1.918082e+00, 2.001528e+01, -7.079516e+02, 1.241027e+04, -1.174042e+05, 6.145034e+05, -1.558542e+06),
    6: (-2.09259, 3.321708e+00, -7.785986e+01, 9.434965e+02, -1.245753e+04, 1.350601e+05, -7.259874e+05, 1.407042e+06),
    7: (-2.781709, 1.066918e+01, -3.063659e+02, 3.817722e+03, -3.148856e+04, 1.970077e+05, -7.749334e+05, 1.298253e+06),
    8: (-0.8719395, 1.607406e+01, -3.165855e+02, 3.597163e+03, -2.56693e+04, 1.14944e+05, -2.911962e+05, 3.183284e+05),
    9: (-0.2942395, -1.243419e+00, -1.208782e+02, 1.363545e+03, -8.277411e+03, 2.941998e+04, -5.782708e+04, 4.778228e+04),
    10: (-2.198422, -4.141496e+00, 1.84598e+00, 7.898369e+01, -4.608915e+02, 1.232841e+03, -1.677979e+03, 9.261661e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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

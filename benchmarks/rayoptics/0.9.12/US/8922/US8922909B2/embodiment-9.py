"""US8922909B2/embodiment-9: miniature camera lens, 5 elements, 3.69 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.69 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.187, None),  # 1: stop
    (1.52, 0.387, (1.543, 56.5)),
    (29.242, 0.085, None),
    (3.037, 0.2, (1.634, 23.8)),
    (1.437, 0.253, None),  # 5
    (-60.133, 0.344, (1.53, 55.8)),
    (-2.482, 0.297, None),
    (-0.638, 0.264, (1.543, 56.5)),
    (-1.185, 0.085, None),
    (1.904, 1.154, (1.535, 55.7)),  # 10
    (-1000.0, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.079, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.84942, -1.4163e-02, -1.1809e-02, 2.2841e-02, -1.1506e-01, 2.0941e-01, -2.2684e-01, 7.1392e-02),
    3: (5.0, 9.7591e-03, 1.529e-02, 1.0224e-01, -3.0889e-01, 2.8111e-01, -2.2442e-01, 7.2363e-02),
    4: (-51.195, -1.5521e-02, 4.9094e-02, -3.6905e-02, -1.6298e-02, -4.0517e-02, 2.105e-02, 3.3764e-03),
    5: (-7.6806, 7.4081e-02, 2.3565e-02, -3.5074e-01, 1.5375e+00, -2.9438e+00, 2.6926e+00, -9.1648e-01),
    6: (5.0, -7.4291e-02, 3.5861e-03, 2.6136e-03, -4.593e-02, -4.0887e-02, 2.9846e-01, -1.9688e-01),
    7: (3.1219, 3.7833e-02, -1.3905e-01, 4.5473e-01, -6.7082e-01, 6.2922e-01, -2.2794e-01, 2.7383e-02),
    8: (-3.3345, -2.1195e-01, 2.5214e-01, -4.2494e-02, -3.8403e-02, 8.531e-03, 2.4778e-02, -1.5273e-02),
    9: (-0.6752, 7.8531e-02, 1.4509e-02, 3.1277e-02, -4.728e-03, -4.997e-03, -7.8422e-04, 1.533e-03),
    10: (-37.148, -1.1881e-01, 6.0938e-02, -2.9963e-02, 1.0496e-02, -1.6264e-03, 7.2885e-05, -2.6697e-06),
    11: (-14.95, -5.9456e-02, 1.519e-02, -4.2929e-03, 5.3201e-04, 6.0534e-06, -1.182e-05, 7.9535e-07),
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

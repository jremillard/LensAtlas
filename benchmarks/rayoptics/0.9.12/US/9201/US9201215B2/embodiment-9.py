"""US9201215B2/embodiment-9: miniature camera lens, 5 elements, 2.88 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.88 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.07, 0.506, (1.544, 55.9)),
    (-81.776, -0.01, None),
    (0.0, 0.045, None),
    (-3.763, 0.24, (1.65, 21.4)),  # 5
    (62.671, 0.295, None),
    (81.301, 0.232, (1.64, 23.3)),
    (18.692, 0.244, None),
    (-2.153, 0.291, (1.64, 23.3)),
    (-2.368, 0.057, None),  # 10
    (1.689, 0.671, (1.535, 56.3)),
    (1.085, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.018264, -7.3747e-02, 3.8517e-01, -2.1896e+00, 4.9843e+00, -6.9761e+00, 2.1504e+00, 0.0),
    3: (-90.0, -2.4656e-02, -2.4201e+00, 1.4487e+01, -4.4194e+01, 6.554e+01, -3.8126e+01, 0.0),
    5: (-41.729, 6.7567e-02, -1.2371e+00, 1.0745e+01, -3.57e+01, 5.7831e+01, -3.5055e+01, 0.0),
    6: (90.0, 1.944e-01, 5.1656e-01, -1.0906e+00, 5.2157e+00, -1.224e+01, 1.4294e+01, 0.0),
    7: (20.0, -4.4e-01, 4.004e-01, -1.0754e+01, 7.555e+01, -2.5021e+02, 4.0492e+02, -2.5636e+02),
    8: (0.78833, 9.2635e-02, -2.5454e+00, 5.4738e+00, -2.0366e+00, -1.3316e+01, 2.5139e+01, -1.3356e+01),
    9: (-61.166, 1.0217e+00, -2.9936e+00, 3.3645e+00, -1.4636e+00, -1.2915e+00, 1.6549e+00, -4.4815e-01),
    10: (-16.991, 9.1806e-01, -2.2025e+00, 2.579e+00, -1.9109e+00, 8.9425e-01, -2.349e-01, 2.5327e-02),
    11: (-9.9931, -4.0099e-01, 6.2492e-02, 1.1014e-01, 4.1023e-03, -5.5916e-02, 2.4181e-02, -3.1982e-03),
    12: (-7.578, -2.0161e-01, 1.2159e-01, -8.4882e-02, 4.3136e-02, -1.3745e-02, 2.3006e-03, -1.4855e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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

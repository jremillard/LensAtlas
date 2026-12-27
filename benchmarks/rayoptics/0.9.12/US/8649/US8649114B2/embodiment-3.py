"""US8649114B2/embodiment-3: miniature camera lens, 3 elements, 3.37 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.129, None),  # 1: stop
    (1.102, 0.497, (1.544, 55.9)),
    (7.791, 0.05, None),
    (0.0, 0.455, (1.65, 21.4)),
    (5.606, 0.641, None),  # 5
    (-15.728, 0.978, (1.535, 56.3)),
    (3.361, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.426, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.5292, -3.5138e-02, 1.9728e-01, -8.9011e-01, 3.3395e-01, 1.4696e+00, -3.0373e+00),
    3: (2.0807, -7.5721e-01, 7.3452e-01, 9.9777e-01, -2.0375e+00, -1.8619e+00, 4.5169e+00),
    4: (-1.0, -6.5971e-01, 1.2953e+00, -3.0731e-01, 1.5392e+00, -4.5889e+00, 4.4162e+00),
    5: (-0.2267, -4.4717e-02, 6.2326e-01, 1.9986e-01, -1.137e+00, 1.1281e+00, 3.7208e+00),
    6: (-1.0, -3.2612e-01, -3.0635e-01, 5.2922e-01, 1.0125e-01, -2.4415e+00, 1.6963e+00),
    7: (-20.0, -1.0437e-01, 1.1741e-02, -1.5998e-02, 1.2904e-02, -7.0524e-03, 1.2383e-03),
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

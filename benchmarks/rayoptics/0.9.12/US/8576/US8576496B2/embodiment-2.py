"""US8576496B2/embodiment-2: miniature camera lens, 2 elements, 2.83 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.83 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.046, None),  # 1: stop
    (1.387, 0.936, (1.544, 55.9)),
    (-9.389, 0.593, None),
    (-12.545, 0.97, (1.64, 23.3)),
    (2.885, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.26563, -1.7013e-01, 1.5627e+00, -1.0738e+01, 3.4784e+01, -4.4782e+01, 0.0),
    3: (-12.399, -2.2112e-01, 1.3543e-01, -1.2331e+00, 1.9147e+00, -1.5103e+00, 0.0),
    4: (-1.0, -4.7809e-01, -1.2269e+00, 9.8278e+00, -4.5732e+01, 9.7114e+01, -8.8882e+01),
    5: (-6.0659, -2.1278e-01, 1.7376e-01, -1.9434e-01, 1.369e-01, -5.6533e-02, 9.9562e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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

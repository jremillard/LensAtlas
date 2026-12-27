"""US8576496B2/embodiment-10: miniature camera lens, 2 elements, 2.67 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.67 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.061, None),  # 1: stop
    (1.231, 1.061, (1.535, 56.3)),
    (0.0, 0.378, None),
    (-39.063, 0.978, (1.64, 23.3)),
    (3.544, 0.4, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.62393, -2.9501e-01, 3.1912e+00, -1.6802e+01, 4.0863e+01, -3.706e+01, 0.0),
    3: (0.0, -3.5669e-01, 4.6615e-01, -2.4507e+00, 2.6116e+00, -8.729e-01, 0.0),
    4: (-1.0, -4.0997e-01, -2.6855e+00, 1.5318e+01, -5.5963e+01, 1.0047e+02, -9.8837e+01),
    5: (-1.0, -1.745e-01, 7.0184e-02, -1.1194e-01, 1.1916e-01, -7.1522e-02, 1.6803e-02),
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

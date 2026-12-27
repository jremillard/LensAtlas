"""US9019631B2/embodiment-6: miniature camera lens, 2 elements, 2.88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.88 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.063, None),  # 1: stop
    (1.351, 0.601, (1.544, 55.9)),
    (31.318, 0.497, None),
    (29.796, 1.451, (1.64, 23.3)),
    (3.477, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.363, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4332, -8.963e-02, 7.0199e-01, -6.0871e+00, 1.9161e+01, -2.7566e+01, 0.0),
    3: (-1.0, -3.3025e-01, -9.5569e-02, -8.7432e-01, -1.3199e-01, 1.3923e-01, 0.0),
    4: (50.0, -4.2473e-01, 5.861e-01, -5.943e+00, 1.7413e+01, -2.5525e+01, 0.0),
    5: (-25.525, -2.4536e-03, -8.9757e-03, -1.8666e-02, 1.3224e-02, -4.4429e-03, 6.537e-04),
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

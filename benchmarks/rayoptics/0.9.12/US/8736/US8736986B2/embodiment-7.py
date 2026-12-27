"""US8736986B2/embodiment-7: miniature camera lens, 2 elements, 2.47 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.47 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.052, None),  # 1: stop
    (1.501, 1.13, (1.544, 55.9)),
    (-3.951, 0.21, None),
    (0.0, 0.22, None),
    (5.549, 0.808, (1.583, 30.2)),  # 5
    (1.363, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.978, -2.3625e-01, 3.4574e+00, -2.0863e+01, 5.3216e+01, -4.4781e+01, 0.0),
    3: (29.913, -3.3462e-01, 7.5634e-01, -2.5463e+00, 3.4406e+00, -1.5102e+00, 0.0),
    5: (-30.0, -7.4073e-01, -6.9703e-01, 8.2879e+00, -4.3892e+01, 9.7113e+01, -8.8882e+01),
    6: (-6.1946, -2.1365e-01, 2.0237e-01, -2.0466e-01, 1.3535e-01, -5.2391e-02, 8.7521e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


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

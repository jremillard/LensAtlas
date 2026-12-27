"""US9019631B2/embodiment-5: miniature camera lens, 2 elements, 2.86 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.86 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.081, None),  # 1: stop
    (1.198, 0.469, (1.544, 55.9)),
    (40.0, 0.727, None),
    (-7.8, 1.204, (1.64, 23.3)),
    (3.287, 0.3, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.2343, -9.1659e-02, 1.0572e+00, -7.6786e+00, 2.2198e+01, -2.6706e+01, 0.0),
    3: (-1.0, -9.3633e-02, -1.1281e+00, 3.3364e+00, -6.2103e+00, 2.4338e+00, 0.0),
    4: (2.2607, -4.0286e-01, -1.4048e+00, 5.7029e+00, -1.0477e+01, -4.8128e-01, 0.0),
    5: (3.7183, -2.6132e-01, 2.1298e-01, -1.9223e-01, 1.2442e-01, -5.2787e-02, 9.6901e-03),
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

"""US9176305B2/example-7: camera lens, 6 elements, 4.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.4696, 1.75, (1.755, 52.3)),  # 1
    (3.4794, 1.75, None),
    (8.6639, 2.5, (1.883, 40.8)),
    (-16.9646, 0.25, None),
    (0.0, 0.7, None),  # 5: stop
    (-13.0471, 0.8, (1.63355, 23.6)),
    (6.0265, 0.5, None),
    (40.0006, 2.95, (1.58313, 59.4)),
    (-4.089, 0.15, None),
    (4.7573, 2.85, (1.53389, 56)),  # 10
    (-6.758, 1.0, None),
    (-4.8327, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.1235, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.3142812e-02, -7.0776465e-02, 8.6542616e-02, -5.9087402e-02, 2.0950626e-02, -3.0994875e-03),
    7: (-1.0, 9.504705e-03, -1.6268456e-02, 7.0260769e-03, 2.3372241e-03, -2.3049871e-03, 4.2815738e-04),
    10: (-1.0, 5.144664e-04, 8.0159611e-04, -6.6634317e-04, 6.6318695e-04, -1.9777407e-04, 2.5499511e-05),
    11: (-1.0, 4.2379048e-03, -6.569414e-03, 4.5466236e-03, -1.7419005e-03, 3.6491526e-04, -2.7430523e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

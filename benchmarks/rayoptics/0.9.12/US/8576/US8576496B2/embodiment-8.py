"""US8576496B2/embodiment-8: miniature camera lens, 2 elements, 2.43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.43 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.006, None),  # 1: stop
    (2.458, 0.796, (1.544, 55.9)),
    (-1.639, 0.721, None),
    (-74.627, 0.72, (1.64, 23.3)),
    (1.877, 0.3, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.797, -3.2687e-01, 3.5113e+00, -2.9725e+01, 8.2869e+01, -4.4782e+01, 0.0),
    3: (-0.43078, -2.5238e-01, -2.0167e-01, -8.6482e-01, 1.2902e+00, -1.5103e+00, 0.0),
    4: (-100.0, -6.5439e-01, -4.5406e-01, 7.0484e+00, -4.1735e+01, 9.6632e+01, -8.6371e+01),
    5: (-0.25348, -3.6082e-01, 2.4892e-01, -2.1386e-01, 1.366e-01, -5.388e-02, 8.7737e-03),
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

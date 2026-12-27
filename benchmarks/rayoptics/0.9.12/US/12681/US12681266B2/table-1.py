"""US12681266B2/table-1: camera lens, 4 elements, 27.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 27.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (5.5081, 2.005, (1.497, 81.6)),
    (-310.228, 2.985, None),
    (-5.5588, 0.89, (1.639, 23.5)),
    (6.9643, 0.64, None),  # 5
    (11.5227, 0.97, (1.661, 20.4)),
    (-11.337, 0.394, None),
    (13.3793, 0.75, (1.544, 56)),
    (11.8607, 5.0, None),
    (0.0, 0.21, (1.518, 64.2)),  # 10
    (0.0, 10.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-0.9528, 3.277e-04, 1.257e-04, 1.648e-05, -1.073e-05, 1.437e-06, 0.0, 0.0, 0.0, 0.0),
    5: (-3.1, 1.95e-04, 7.398e-04, -1.509e-04, 4.045e-06, 4.971e-06, -4.709e-07, 5.484e-08, 0.0, 0.0),
    6: (0.0, -1.157e-03, 1.511e-03, -8.219e-04, 3.815e-04, -1.246e-04, 2.304e-05, -1.198e-06, -1.72e-07, 1.959e-08),
    7: (0.0, -1.357e-03, 7.943e-04, -5.222e-04, 3.042e-04, -1.192e-04, 2.593e-05, -1.968e-06, -1.401e-07, 2.531e-08),
    8: (0.4005, -3.3e-03, -6.406e-04, 2.869e-05, 5.377e-06, 3.333e-06, -7.272e-07, -2.002e-07, 1.31e-07, -1.54e-08),
    9: (0.7832, -1.519e-03, -4.171e-04, -2.19e-04, 1.371e-04, -2.483e-05, -6.995e-07, 3.776e-07, 1.273e-07, -2.443e-08),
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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

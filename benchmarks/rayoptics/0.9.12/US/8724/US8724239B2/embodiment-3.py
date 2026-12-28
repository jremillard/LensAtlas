"""US8724239B2/embodiment-3: miniature camera lens, 3 elements, 1.33 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.33 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.4935, 0.24, (1.583, 30.2)),  # 1
    (81.3008, 0.141, None),
    (0.0, 0.05, None),  # 3: stop
    (-43.352, 0.692, (1.53, 55.8)),
    (-0.49058, 0.05, None),  # 5
    (1.20876, 0.24, (1.607, 26.6)),
    (0.58316, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.22575e+00, -3.51642e-01, -3.96555e+00, 2.34719e+01, -8.58867e+01, 8.66176e+01, 0.0),
    2: (-1.0, 3.33711e+00, -6.41164e-01, 5.09961e+01, 4.58943e+01, -2.08712e+00, 0.0, 0.0),
    4: (-1.0, 1.25278e+00, -6.24923e-01, -2.29488e+01, 4.29831e+01, -2.03117e+00, 0.0, 0.0),
    5: (-0.783817, 6.2442e-02, 1.06416e+00, -1.26835e+01, 2.50566e+01, -2.08332e+01, -2.31759e+01, 0.0),
    6: (-28.1389, -6.84838e-01, -2.3981e+00, 5.29625e+00, -1.45595e+00, -8.81483e+01, -1.0268e+01, 1.62863e+02),
    7: (-1.06371, -3.15407e+00, 1.02325e+01, -3.09869e+01, 5.71396e+01, -5.564e+01, 1.62487e+01, 8.31871e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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

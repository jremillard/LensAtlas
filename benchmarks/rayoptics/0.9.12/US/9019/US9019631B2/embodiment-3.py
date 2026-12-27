"""US9019631B2/embodiment-3: camera lens, 2 elements, 2.98 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.98 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.014, None),  # 1: stop
    (1.153, 0.614, (1.544, 55.9)),
    (100.0, 0.084, None),
    (0.0, 0.535, None),
    (-2.966, 1.357, (1.64, 23.3)),  # 5
    (7.519, 0.1, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.101, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.65677, -1.8904e-02, 9.7788e-02, -1.1837e+00, 2.2328e+00, -4.2258e+00, -3.6043e-03),
    3: (-90.0, -1.4519e-01, -5.1867e-01, 1.2431e+00, -5.4531e+00, 5.1748e+00, 0.0),
    5: (19.379, -4.7383e-01, 1.9158e+00, -1.8302e+01, 6.2488e+01, -8.8622e+01, 0.0),
    6: (25.221, -5.763e-02, -7.6879e-02, 8.1519e-02, -5.8352e-02, 2.2279e-02, 0.0),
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

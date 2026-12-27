"""US10690889B2/embodiment-2: miniature camera lens, 5 elements, 8.539 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.539 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.303, None),  # 1: stop
    (8.261790636, 0.597, (1.5441, 56.0637)),
    (33.88528486, 0.1, None),
    (4.871581331, 0.602, (1.5441, 56.0637)),
    (-10.64941939, 0.112, None),  # 5
    (16.66358676, 0.423, (1.5441, 56.0637)),
    (7.498968538, 0.141, None),
    (39.92299055, 0.557, (1.66099, 20.3809)),
    (3.421821492, 2.283, None),
    (2.663392777, 2.0, (1.5441, 56.0637)),  # 10
    (3.85755117, 0.696, None),
    (0.0, 0.15, (1.517, 64.135)),
    (0.0, 2.655, None),
]

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5184188, 3.117864e-03, -4.246085e-04),
    3: (0.0, -3.773439e-03, 2.016456e-04),
    4: (0.0, -1.53883e-02, 5.55763e-04),
    5: (0.0, 1.31353e-02, -7.759606e-04),
    6: (0.0, 6.067038e-03, 1.338885e-04),
    7: (0.0, -3.655604e-03, -1.186778e-04),
    8: (0.0, 1.285862e-02, -4.433928e-04),
    9: (0.0, -1.269065e-02, 2.016342e-03),
    10: (-2.294827, 3.028643e-03, -8.845356e-04),
    11: (0.9205219, -1.293221e-03, -1.779086e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

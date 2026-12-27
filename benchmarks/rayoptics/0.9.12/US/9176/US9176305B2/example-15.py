"""US9176305B2/example-15: camera lens, 6 elements, 4.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.99 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-26.1336, 1.7501, (1.58913, 61.1)),  # 1
    (3.7248, 1.2501, None),
    (6.2751, 2.5, (1.883, 40.8)),
    (-8.5107, 0.2573, None),
    (0.0, 0.7014, None),  # 5: stop
    (-4.3476, 0.8, (1.61396, 25.5)),
    (9.5982, 0.6418, None),
    (18.4918, 2.95, (1.62041, 60.3)),
    (-4.6259, 0.15, None),
    (6.8235, 2.8501, (1.53389, 56)),  # 10
    (-10.5477, 1.0, None),
    (-7.7189, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.3049, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.2098628e-02, -5.9699773e-02, 8.0026742e-02, -5.7200862e-02, 2.1426482e-02, -3.2961804e-03),
    7: (-1.0, 8.9449964e-03, -8.3314143e-03, 3.8237431e-03, 2.1803695e-03, -1.4473161e-03, 2.1119664e-04),
    10: (-1.0, 2.0514177e-04, -1.1406246e-04, -1.054348e-03, 6.4432258e-04, -1.915252e-04, 2.4553639e-05),
    11: (-1.0, 3.7553079e-03, -6.5000368e-03, 3.9020031e-03, -1.7645915e-03, 3.9151478e-04, -2.9196749e-05),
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

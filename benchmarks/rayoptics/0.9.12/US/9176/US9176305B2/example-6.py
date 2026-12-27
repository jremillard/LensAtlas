"""US9176305B2/example-6: camera lens, 6 elements, 4.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.62 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.4575, 1.75, (1.58913, 61.1)),  # 1
    (3.26, 1.75, None),
    (13.6719, 2.8, (1.883, 40.8)),
    (-6.8257, 0.25, None),
    (0.0, 0.7, None),  # 5: stop
    (-8.2278, 0.8, (1.61396, 25.5)),
    (5.8228, 0.5, None),
    (0.0, 2.95, (1.6228, 57.1)),
    (-4.9433, 0.15, None),
    (5.4172, 2.85, (1.53389, 56)),  # 10
    (-5.4513, 1.0, None),
    (-5.8223, 0.7, (1.92286, 18.9)),
    (-35.0, 2.1042, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 1.6063569e-02, -7.4794148e-02, 8.0971002e-02, -5.6411428e-02, 2.3218356e-02, -4.0204158e-03),
    7: (-1.0, 3.5923699e-03, -2.9163453e-02, 8.2294448e-03, 4.1293627e-03, -2.0275166e-03, 2.1786546e-04),
    10: (-1.0, -1.5436303e-04, -6.5226132e-04, -7.9417578e-04, 6.3276256e-04, -2.0192203e-04, 2.8160436e-05),
    11: (-1.0, 2.8639683e-03, -5.4333976e-03, 4.3861463e-03, -1.8014827e-03, 3.6013912e-04, -2.3407575e-05),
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

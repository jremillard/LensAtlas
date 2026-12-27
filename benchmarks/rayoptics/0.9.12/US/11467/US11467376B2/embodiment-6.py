"""US11467376B2/embodiment-6: telephoto lens, 3 elements, 28.19 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.19 / 3.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.528, 1.524, (1.835, 42.7)),  # 1
    (21.795, 0.14, None),
    (14.043, 0.7, (1.847, 23.8)),
    (6.903, 1.846, None),
    (-7.734, 0.99, (1.545, 56.1)),  # 5
    (-6.803, -0.3, None),
    (0.0, 5.3, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.612, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, -1.091e-03, -1.4629e-04, 5.7949e-05, -1.0511e-05, 1.109e-06, -6.1101e-08, 1.3694e-09),
    6: (0.0, -4.799e-04, -1.3408e-04, 5.1256e-05, -8.8028e-06, 8.7361e-07, -4.5351e-08, 9.5994e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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

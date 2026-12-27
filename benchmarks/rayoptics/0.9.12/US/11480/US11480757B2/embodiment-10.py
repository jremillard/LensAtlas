"""US11480757B2/embodiment-10: telephoto lens, 3 elements, 29.02 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 29.02 / 3.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.703, 2.278, (1.714, 38.9)),  # 1
    (-34.481, 0.02, None),
    (-128.847, 0.602, (1.728, 28.3)),
    (6.178, 1.45, None),
    (-10.879, 0.9, (1.691, 54.9)),  # 5
    (-9.071, -0.316, None),
    (0.0, 5.0, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 9.953, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.19859, -1.5354e-04, 3.8293e-06, -1.771e-06, 2.4117e-07, -1.5391e-08, 4.0608e-10, 0.0),
    2: (0.0, 3.2337e-04, 5.8236e-06, -3.6193e-06, 7.4901e-07, -7.3748e-08, 3.5986e-09, -6.6155e-11),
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

"""US11480757B2/embodiment-7: telephoto lens, 3 elements, 28.22 mm, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.22 / 3.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.994, 1.616, (1.566, 37.4)),  # 1
    (20.007, 0.055, None),
    (8.656, 0.814, (1.614, 26)),
    (3.743, 1.329, None),
    (24.681, 0.989, (1.804, 46.6)),  # 5
    (-55.436, -0.02, None),
    (0.0, 5.02, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.786, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0214, 1.1253e-05, -1.5239e-04, 2.684e-05, -2.5652e-06, 1.4036e-07, -4.1297e-09, 4.594e-11),
    2: (0.0, -3.1455e-03, 8.8774e-04, -1.8551e-04, 2.2826e-05, -1.5924e-06, 5.8485e-08, -8.8379e-10),
    3: (0.0, -5.3999e-03, 1.5974e-03, -3.5418e-04, 4.4949e-05, -3.2303e-06, 1.2322e-07, -1.94e-09),
    4: (-0.5219, -3.7578e-03, 7.8779e-04, -2.3161e-04, 3.649e-05, -3.262e-06, 1.5691e-07, -3.1597e-09),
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

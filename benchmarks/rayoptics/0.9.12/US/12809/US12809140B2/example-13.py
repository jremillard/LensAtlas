"""US12809140B2/example-13: zoom lens, 17 elements, 18.02 to 282.99 mm, f/3.51 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (18.02, 3.51, 0.6949, 36.7248, 1.47, 8.8726, 13.9964),
    2: (61.29, 4.89, 31.3627, 14.9949, 2.9861, 4.214, 40.2988),
    3: (282.99, 6.3, 75.8092, 0.6994, 4.9562, 1.1963, 62.1276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-5.4378691, -9.4533098e-07, 3.1610271e-08, 1.1127063e-10, 1.3120402e-11, -9.3628399e-14),
    23: (-5.0685567, 1.1073818e-05, -6.0258188e-08, 1.8523237e-09, -1.0438205e-11, 3.1692852e-14),
    24: (-2.222654, -4.286254e-06, 5.8435008e-08, -9.6721566e-10, 7.6090898e-12, -3.391777e-14),
    25: (0.2064115, 2.6032925e-05, 8.7679474e-10, -6.4748457e-10, 8.1838289e-12, -5.1132146e-14),
    26: (-6.0000038, 1.4620815e-05, -1.1676197e-07, 6.0455949e-10, -3.9255593e-12, -1.0764587e-14),
    27: (-1.50938117, 2.53043e-05, -1.3082083e-07, 1.896142e-09, -3.2396564e-11, 1.4466216e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.8581, 1.526, (1.98441, 30.16)),  # 1
        (86.4039, 6.2351, (1.515, 78.87)),
        (-417.4069, 0.1002, None),
        (84.8919, 4.6358, (1.59644, 66.4)),
        (744.2541, d5, None),  # 5
        (-544.9347, 0.9096, (1.7499, 54.18)),
        (23.9626, 4.4899, None),
        (-291.2788, 0.7489, (1.63355, 60.98)),
        (23.1529, 0.1001, None),
        (23.5734, 3.3855, (1.92224, 18.89)),  # 10
        (59.2148, 2.415, None),
        (-60.8481, 0.7039, (1.73386, 55.82)),
        (-904.5, d13, None),
        (28.635, 3.764, (1.64474, 33.95)),
        (-105.0828, 4.7461, None),  # 15
        (0.0, 2.4294, None),  # 16: stop
        (26.3935, 4.4815, (1.43599, 90.9)),
        (-25.4163, 0.6408, (1.9931, 23.84)),
        (88.9692, 0.1002, None),
        (24.8693, 3.5827, (1.47126, 85.53)),  # 20
        (-73.8984, d21, None),
        (-44.3957, 0.6428, (1.5373, 75.47)),
        (33.3006, d23, None),
        (21.3771, 4.9944, (1.72988, 56.23)),
        (-34.1214, 1.1957, None),  # 25
        (337.7282, 0.6438, (1.76093, 48.61)),
        (20.8753, 8.7103, None),
        (49.453, 6.8371, (1.78813, 25.7)),
        (-15.2092, 0.6708, (1.85144, 43.8)),
        (-96.2466, 0.8857, None),  # 30
        (-39.566, 0.6769, (2.00001, 26.31)),
        (-2769.9276, d32, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

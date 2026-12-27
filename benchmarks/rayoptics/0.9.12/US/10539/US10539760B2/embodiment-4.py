"""US10539760B2/embodiment-4: wide-angle lens, 6 elements, 4.22 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.22 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.088, 1.2, (1.804, 46.5)),  # 1
    (4.463, 3.788, None),
    (-8.102, 1.293, (1.657, 21.2)),
    (25.657, 0.359, None),
    (12.654, 4.15, (2.001, 25.5)),  # 5
    (-12.654, 2.199, None),
    (0.0, 0.253, None),  # 7: stop
    (7.39, 2.675, (1.534, 55.9)),
    (-4.432, -0.316, None),
    (0.0, 0.421, None),  # 10
    (32.043, 1.064, (1.657, 21.2)),
    (2.989, 0.332, None),
    (8.803, 1.99, (1.534, 55.9)),
    (-11.06, 3.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.91, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.0773, 4.9861e-04, -5.8167e-05, 1.8662e-06, 0.0),
    4: (-84.569, 3.8606e-03, -1.3951e-04, 3.8038e-06, 0.0),
    8: (-0.44574, 1.2485e-03, 4.347e-05, 2.1477e-06, -1.4914e-07),
    9: (-10.416, -1.8006e-03, 2.6134e-04, -1.6358e-05, 2.8597e-08),
    11: (-72.663, -8.7787e-03, 6.0398e-04, -3.4403e-05, 1.6662e-07),
    12: (-4.8721, 9.8449e-04, -7.734e-05, -2.1716e-06, 1.1191e-07),
    13: (-21.186, 9.1496e-03, -7.4117e-04, 3.6967e-05, -6.2998e-07),
    14: (7.4993, 2.7731e-03, 5.1329e-05, 1.7064e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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

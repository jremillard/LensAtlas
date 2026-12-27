"""US12405447B2/embodiment-1: wide-angle lens, 8 elements, 2.4 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.4 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.6574, 0.8, (1.804, 39.6)),  # 1
    (3.2467, 2.362, None),
    (-6.2966, 0.86, (1.544, 56)),
    (13.8696, 2.613, None),
    (0.0, 0.032, None),  # 5: stop
    (10.8982, 1.293, (1.8, 42.2)),
    (-6.8576, 0.861, None),
    (14.4509, 0.977, (1.534, 55.9)),
    (-12.7359, 0.248, None),
    (0.0, -0.086, None),  # 10
    (6.3573, 1.738, (1.729, 54.7)),
    (-5.7679, 0.005, (1.55, 43.9)),
    (-5.7679, 0.6, (1.923, 18.9)),
    (4.9211, 0.277, None),
    (5.2185, 1.179, (1.544, 56)),  # 15
    (-25.1738, 1.5, None),
    (0.0, 0.7, (1.516, 64.1)),
    (0.0, 0.832, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1.09584, 1.8922923e-02, -2.8274171e-03, 3.7208899e-04, -3.5578309e-05, 2.0062293e-06, -4.4180722e-08, -3.0286529e-10),
    4: (20.0675, 2.5704233e-02, -8.5814373e-04, -4.0456143e-04, 3.5911982e-04, -9.4293697e-05, 1.2777705e-05, -7.5609813e-07),
    8: (-52.2907, 5.0344354e-03, 1.0079515e-03, -1.6094015e-04, 2.9165429e-05, 1.0441488e-05, -3.997053e-06, 4.0368928e-07),
    9: (11.5381, 3.244637e-03, 1.0641986e-03, 3.6014885e-04, -2.3568404e-04, 9.0199549e-05, -1.6376871e-05, 1.2399398e-06),
    15: (-1.55918, -9.6140022e-03, 6.9986538e-04, -2.6965316e-04, 1.5255773e-04, -5.0625508e-05, 8.9978888e-06, -5.5763402e-07),
    16: (59.6361, -3.3558075e-03, -1.0622954e-03, 6.8942782e-04, -2.4867892e-04, 5.4110134e-05, -6.4269507e-06, 3.5576392e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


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

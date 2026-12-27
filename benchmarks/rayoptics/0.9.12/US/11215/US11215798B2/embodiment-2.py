"""US11215798B2/embodiment-2: miniature camera lens, 6 elements, 3.89 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.89 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.341, 0.845, (1.545, 56.1)),
    (-6.298, 0.123, None),
    (0.0, 0.069, None),
    (0.0, 0.148, (1.701, 14.7)),  # 5
    (5.847, 0.217, None),
    (5.48, 0.297, (1.614, 26)),
    (5.623, 0.364, None),
    (-2.934, 0.445, (1.614, 26)),
    (-2.848, 0.033, None),  # 10
    (1.708, 0.369, (1.544, 56)),
    (2.848, 0.378, None),
    (2.607, 0.34, (1.534, 55.9)),
    (1.138, 0.341, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.1788, 3.0735e-02, 3.9704e-02, -3.3759e-01, 5.5437e-01, -3.922e-01, 1.5971e-02, 7.4381e-02, 0.0, 0.0),
    3: (-59.086, -5.8728e-02, -3.381e-01, 1.4498e+00, -3.5201e+00, 4.8674e+00, -3.536e+00, 1.0498e+00, 0.0, 0.0),
    5: (0.0, 1.5896e-01, -4.6696e-01, 1.7025e+00, -3.7265e+00, 4.4982e+00, -2.6713e+00, 5.9492e-01, 0.0, 0.0),
    6: (-98.554, 2.0247e-01, -4.5413e-01, 1.5477e+00, -3.0296e+00, 2.9543e+00, -1.0958e+00, 0.0, 0.0, 0.0),
    7: (16.386, -1.2141e-01, -5.8919e-01, 2.049e+00, -3.3245e+00, 2.7872e+00, -9.0602e-01, 0.0, 0.0, 0.0),
    8: (13.736, -1.3722e-02, -6.2314e-01, 1.1887e+00, -1.0773e+00, 2.6891e-01, 2.7164e-01, -1.3834e-01, 0.0, 0.0),
    9: (0.27996, 4.8901e-01, -8.4713e-01, 7.233e-01, -2.2992e-01, -1.8719e-01, 1.7413e-01, -3.7889e-02, 0.0, 0.0),
    10: (-3.0584, 3.0922e-01, -5.4847e-01, 4.3891e-01, -1.1111e-01, -9.4595e-02, 8.1454e-02, -2.2403e-02, 2.0535e-03, 0.0),
    11: (-0.68233, -7.4141e-02, -1.7843e-01, 2.3598e-01, -2.2956e-01, 1.6841e-01, -8.5061e-02, 2.6681e-02, -4.5476e-03, 3.1714e-04),
    12: (-39.901, 9.1858e-02, -1.9369e-01, 1.5401e-01, -8.6003e-02, 3.5496e-02, -1.0025e-02, 1.7382e-03, -1.5973e-04, 5.6409e-06),
    13: (0.046412, -3.9082e-01, 1.148e-01, 4.1444e-02, -4.0949e-02, 1.3406e-02, -2.319e-03, 2.1751e-04, -9.2969e-06, 5.9337e-08),
    14: (-1.1697, -4.5678e-01, 3.3279e-01, -1.8894e-01, 7.8871e-02, -2.2823e-02, 4.3556e-03, -5.1804e-04, 3.4624e-05, -9.8989e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

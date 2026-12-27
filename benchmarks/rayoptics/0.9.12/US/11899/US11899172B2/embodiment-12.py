"""US11899172B2/embodiment-12: miniature camera lens, 5 elements, 3.49 mm, f/1.12. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 3
EPD = 3.49 / 1.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.137, 0.522, (1.634, 20.4)),  # 1
    (-2.363, 0.009, None),
    (0.0, 0.041, None),  # 3: stop
    (-6.168, 0.3, (1.525, 55.9)),
    (1.502, 0.21, None),  # 5
    (0.0, 0.216, None),
    (2.848, 1.12, (1.634, 20.4)),
    (-6.495, 0.641, None),
    (-1.427, 0.536, (1.634, 20.4)),
    (-1.667, 0.075, None),  # 10
    (2.027, 0.808, (1.634, 20.4)),
    (1.652, 0.6, None),
    (0.0, 0.21, (1.508, 64.2)),
    (0.0, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-50.781, 6.8581e-02, -8.69e-02, 4.5787e-02, -1.0138e-02, 7.7648e-04, 0.0, 0.0, 0.0, 0.0),
    2: (-24.897, 3.6638e-02, -5.4636e-02, 4.7118e-02, -1.4628e-02, 1.6952e-03, 0.0, 0.0, 0.0, 0.0),
    4: (9.9076, 5.2986e-02, -1.5262e-02, 3.5082e-02, -2.1839e-02, 5.3994e-03, -4.9083e-04, 0.0, 0.0, 0.0),
    5: (-11.535, -2.5945e-02, 1.6992e-02, -1.7794e-02, 4.1376e-03, -4.47e-05, -6.6635e-05, 0.0, 0.0, 0.0),
    7: (-1.0, -5.4409e-02, 2.3612e-02, -2.0013e-02, 1.1319e-02, -7.6696e-03, 2.9069e-03, -3.8167e-04, 0.0, 0.0),
    8: (-25.33, -1.9043e-02, -7.2529e-03, 1.2717e-02, -1.3069e-02, 5.7079e-03, -9.3988e-04, 3.6242e-05, 0.0, 0.0),
    9: (-8.1022, -1.8606e-01, 1.7485e-01, -1.4077e-01, 8.6883e-02, -4.2257e-02, 1.8412e-02, -6.134e-03, 1.2028e-03, -9.9315e-05),
    10: (-0.66335, -1.8518e-01, 4.6103e-01, -6.5294e-01, 6.1325e-01, -3.8427e-01, 1.5838e-01, -4.09e-02, 5.9618e-03, -3.7208e-04),
    11: (-19.488, -9.4744e-02, 9.8139e-02, -8.8556e-02, 4.1839e-02, -8.3649e-03, -1.0212e-03, 8.5361e-04, -1.5393e-04, 9.3748e-06),
    12: (-0.6176, -1.9062e-01, 1.1288e-01, -6.3925e-02, 2.6305e-02, -7.6509e-03, 1.5183e-03, -1.9572e-04, 1.4781e-05, -4.9647e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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

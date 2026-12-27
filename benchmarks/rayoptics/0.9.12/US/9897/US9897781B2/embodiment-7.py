"""US9897781B2/embodiment-7: miniature camera lens, 7 elements, 2.624 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.624 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.68225754, 1.452, (1.517, 64.2)),  # 1
    (7.298337231, 2.569, None),
    (12.45650401, 0.801, (1.565, 58)),
    (3.703993783, 3.249, None),
    (26.31626205, 11.783, (1.565, 54.5)),  # 5
    (-8.639493018, 0.288, None),
    (0.0, -0.238, None),  # 7: stop
    (4.064827254, 3.088, (1.565, 54.5)),
    (-6.157385138, 0.381, None),
    (-5.983904009, 0.539, (1.65, 21.4)),  # 10
    (4.033827477, 0.304, None),
    (7.747863642, 1.401, (1.565, 58)),
    (-28.036996, 1.355, None),
    (5.390659247, 1.506, (1.565, 58)),
    (11.86441879, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.9030763, 5.880567e-06, -9.730617e-07, -2.310852e-08, -4.725049e-11, 5.367362e-12, 1.227442e-13),
    4: (-0.4595732, -9.443819e-04, -1.635615e-05, -1.587081e-07, -2.652918e-08, -4.457863e-10, 2.169467e-13),
    5: (-50.0, -4.563615e-04, 1.59796e-06, -7.908511e-08, -1.561461e-09, 2.620859e-10, -1.551709e-13),
    6: (-10.46589, -1.581222e-03, 2.714524e-04, -3.412224e-05, 2.622719e-06, 2.005928e-17, 1.324728e-19),
    8: (-0.605769, 1.437279e-03, 2.842665e-04, -3.017984e-05, 3.098673e-06, 8.366494e-17, -2.78123e-19),
    9: (-13.11842, -1.417862e-03, -3.717249e-04, 8.915012e-05, -1.558203e-05, 6.809498e-17, 2.399736e-18),
    10: (3.174776, -1.714679e-03, -4.645822e-04, 1.085692e-04, -2.195867e-05, 1.330467e-16, 4.337817e-18),
    11: (-2.282722, -3.659798e-03, 9.887462e-04, -1.137058e-04, 8.812954e-06, 6.016375e-17, -1.279233e-19),
    12: (-18.12252, 5.412554e-03, -1.604392e-04, 7.668277e-06, -1.390266e-06, 8.098117e-17, -3.251733e-20),
    13: (29.78964, -4.300685e-05, 7.089932e-04, 1.354278e-05, -4.248948e-06, -4.650184e-17, 2.923311e-18),
    14: (-6.908811, -1.416516e-03, 6.629764e-06, 3.272746e-06, -7.201025e-08, -5.103509e-11, 1.776374e-19),
    15: (-1.384227, -2.848358e-03, -8.033915e-06, 4.388326e-06, -1.192304e-07, 7.933572e-10, 6.543896e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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

"""Ultra wide projection lens with a curved mirror, 6.315 mm, F/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.75803, -6.15235e-08, 5.75012e-12, -7.00202e-17, 0.0),
    3: (-12.92508, -4.43591e-08, 2.1072e-12, -2.33211e-18, -1.25537e-21),
    4: (1.75803, -6.15235e-08, 5.75012e-12, -7.00202e-17, 0.0),
    6: (-1.45678, 9.42139e-06, -3.72048e-10, 3.67301e-12, -1.22045e-14),
    18: (0.0, -5.66947e-06, -2.90501e-09, -4.5629e-11, 1.23761e-13),
    25: (1.608862, 2.90817e-06, 5.58643e-10, -7.511e-12, 3.30174e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -185.0, "mirror"),  # 1
    (-264.535, -15.0, 1.49744),
    (-138.71, 15.0, "mirror"),
    (-264.535, 70.05, None),
    (51.686, 2.967, 1.5251),  # 5
    (24.344, 17.976, None),
    (-96.936, 2.318, 1.84666),
    (46.115, 6.948, None),
    (0.0, 80.835, 1.5168),
    (0.0, 0.195, None),  # 10
    (262.123, 28.1, 1.834),
    (-186.456, 13.412, None),
    (67.426, 11.123, 1.834),
    (166.51, 49.698, None),
    (53.729, 2.453, 1.713),  # 15
    (91.801, 0.1, None),
    (0.0, 4.775, None),
    (1577.829, 5.945, 1.8061),
    (88.332, 2.825, None),
    (-86.808, 2.559, 1.80518),  # 20
    (113.09, 0.507, None),
    (52.397, 8.767, 1.497),
    (-28.34, 0.107, None),
    (-831.833, 2.559, 1.8061),
    (54.443, 25.407, None),  # 25
    (107.56, 8.203, 1.497),
    (-97.807, 0.107, None),
    (125.792, 9.268, 1.497),
    (-71.509, 5.0, None),
    (0.0, 35.5, 1.5168),  # 30
    (0.0, 23.0, 1.84666),
    (0.0, 1.0, 1.4601),
    (0.0, 0.7, 1.5168),
    (0.0, 1.035598, None),  # 34
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

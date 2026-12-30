"""Miniature camera lens, 6 elements, 4.326 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.3096e-05, -0.0077522, 0.027173, -0.077363, 0.094978, -0.066391, 0.019259, -0.0022869, 0.0, 0.0),
    2: (-0.0050661, -0.11602, 0.27521, -0.40231, 0.29095, -0.095822, 0.0043789, 0.0024737, 0.0, 0.0),
    3: (0.0069197, -0.17435, 0.42348, -0.5567, 0.39319, -0.099777, -0.012918, 0.0065498, 0.0, 0.0),
    4: (-0.0025853, -0.12075, 0.32093, -0.45563, 0.44034, -0.25242, 0.11049, -0.02967, 0.0, 0.0),
    5: (0.0022078, -0.064554, 0.03961, 0.032971, -0.28316, 0.45553, -0.32601, 0.091477, 0.0, 0.0),
    6: (0.075761, -0.055738, 0.0026956, 0.084503, -0.32345, 0.41873, -0.26132, 0.06482, 0.0, 0.0),
    7: (0.046944, -0.14435, 0.01053, 0.1558, -0.35343, 0.33416, -0.16446, 0.032921, 0.0, 0.0),
    8: (-0.013192, -0.16949, 0.077943, -0.039263, 0.011546, -0.0078459, 0.0059477, -0.00122, 0.0, 0.0),
    9: (0.077019, -0.0074645, -0.042344, -0.0094285, 0.026541, -0.022889, 0.0066625, 0.00043017, -0.00039591, 3.2912e-05),
    10: (-44.699, 0.054031, -0.043121, 0.02646, -0.021739, 0.010859, -0.003067, 0.00051467, -4.9432e-05, 2.1071e-06),
    11: (0.1112, -0.30539, 0.19838, -0.077608, 0.02168, -0.0045053, 0.00071938, -8.7641e-05, 7.1646e-06, -2.7854e-07),
    12: (-8.1878, -0.14997, 0.084696, -0.033079, 0.0075243, -0.00079053, -1.776e-05, 1.3218e-05, -1.2153e-06, 3.6877e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.65682, 0.598, 1.5441),  # 1
    (4.44584, 0.056, None),
    (4.27155, 0.233, 1.6614),
    (2.36212, 0.257, None),
    (2.92027, 0.441, 1.5441),  # 5
    (7.14159, 0.448, None),
    (5.75237, 0.325, 1.6398),
    (4.83575, 0.393, None),
    (6.19213, 0.564, 1.5441),
    (-4.28608, 0.243, None),  # 10
    (10.14013, 0.343, 1.5441),
    (1.41653, 0.35, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.392, None),  # 14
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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

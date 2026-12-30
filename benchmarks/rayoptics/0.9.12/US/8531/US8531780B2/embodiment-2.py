"""Miniature camera lens, 4 elements, 4.24 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.33264, 0.00734329, -0.0064145, 1.44032e-05, 7.12716e-05, -2.93603e-06, 0.0, 0.0),
    2: (-0.945681, 0.0470719, -0.0127961, 0.00336768, -0.00192687, -0.000876364, 0.000225838, 0.0),
    3: (-0.743492, 0.0172297, 0.0101582, -0.00829258, 0.00673649, -0.00192479, 0.00024422, -3.06762e-05),
    4: (17.5147, -0.00288376, 0.0108313, 4.09024e-05, 0.00181848, -5.32333e-05, -6.53622e-05, 1.09514e-05),
    6: (-1.0, -0.235377, 0.0849848, -0.0369112, 0.013682, -0.00997343, 0.00466106, -0.000938111),
    7: (-11.5455, -0.116843, 0.0349282, 0.00260589, -0.00620284, 0.00202846, -3.64836e-05, -7.14048e-05),
    8: (-1.0, 0.0126862, -0.00639716, 0.0176737, -0.0053347, -0.000789141, 0.000649125, -9.96671e-05),
    9: (-0.612172, 0.0143653, 0.00654886, 0.00125424, 0.0055192, -0.0026266, 0.000460386, -4.91599e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64261, 0.666, 1.544),  # 1
    (0.8686, 1.728, None),
    (2.46949, 0.849, 1.544),
    (-6.0861, 0.05, None),
    (0.0, 0.733, None),  # 5
    (6.6092, 0.328, 1.65),
    (2.29033, 0.216, None),
    (-18.8929, 0.78, 1.53),
    (-1.95355, 2.5, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.858, None),  # 13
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

"""Wide-angle lens, 4 elements, 2.14 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.2456, 0.029247, 0.015296, -0.024691, 0.019903, -0.00014463, -0.0059714, 0.002284),
    2: (5.0, 0.11008, -0.14043, 0.099462, 0.27193, -0.78784, 0.78026, -0.28649),
    4: (-45.1459, -0.2133, -0.23131, -0.44516, 0.30224, 5.0344e-12, 5.7851e-13, -5.3988e-13),
    5: (-0.0968, -0.048956, 0.32558, -0.36404, 0.058302, 0.048752, 1.8133e-09, 3.081e-10),
    6: (-1.4809, 0.12505, -0.13994, 0.32332, -0.16067, -0.0011485, 0.0019611, 0.0065385),
    7: (-0.9983, -0.038901, 0.047375, -0.091492, 0.050488, 0.00093052, 8.3495e-05, 6.9163e-05),
    8: (-0.6818, -0.20272, 0.064779, -0.02849, 0.0069829, -0.00067768, 1.3197e-05, -2.2037e-06),
    9: (-0.7823, -0.20575, 0.081546, -0.035375, 0.010383, -0.0019585, 0.00020925, -9.5339e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.516, 0.6133, 1.64),  # 1
    (3.1543, 0.3155, None),
    (0.0, 0.1904, None),
    (-6.0469, 0.685, 1.55),
    (-1.0999, 0.1426, None),  # 5
    (-0.6725, 0.6325, 1.55),
    (-0.8812, 0.03, None),
    (1.2316, 0.7442, 1.55),
    (1.1563, 0.7308, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.3, None),  # 11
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

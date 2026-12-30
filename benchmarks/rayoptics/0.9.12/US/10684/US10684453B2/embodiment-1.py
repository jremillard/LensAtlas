"""Infrared projection lens, 5 elements, 1.54 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 3
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-0.656, 0.0, 0.0, -0.021, 0.0, 2.36, 0.0, -28.0, 0.0, 172.0, 0.0, -591.0, 0.0, 734.0),
    2: (-7.26, 0.0, 0.0, -0.126, 0.0, -7.1, 0.0, 129.0, 0.0, -1640.0, 0.0, 9520.0, 0.0, -20200.0),
    4: (-2.48, 0.0, 0.0, -1.43, 0.0, -6.91, 0.0, 56.3, 0.0, -210.0, 0.0, 0.0, 0.0, 0.0),
    5: (-11.2, 0.0, 0.0, -6.63, 0.0, 57.0, 0.0, -358.0, 0.0, 1320.0, 0.0, -2660.0, 0.0, 2610.0),
    6: (-1.85, 0.0, 0.0, -3.82, 0.0, 6.16, 0.0, 68.1, 0.0, -436.0, 0.0, 925.0, 0.0, -650.0),
    7: (-1.01, 0.0, 0.0, 0.267, 0.0, -1.11, 0.0, -1.82, 0.0, 22.7, 0.0, -37.0, 0.0, 17.1),
    8: (1.33, -0.448, -0.359, 0.304, 0.0941, 0.0916, -0.00365, 0.00638, -0.0169, -0.0419, -0.0154, -0.00122, 0.00425, 0.0184),
    9: (34.3, 0.0, 0.0, -0.699, 0.0, 1.31, 0.0, -2.44, 0.0, 2.64, 0.0, -1.51, 0.0, 0.364),
    10: (80.0, -0.0138, 0.0482, 0.317, -0.00475, -0.413, -0.00113, 0.18, -0.00043, -0.0237, -5.52e-05, -0.00171, 2.17e-05, 0.000421),
    11: (-3.06, -1.39, 1.33, -0.506, -0.0854, 0.122, 0.00284, -0.0851, 0.000941, 0.039, 0.00285, -0.00905, 0.000184, 0.000399),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.996, 0.314, 1.6337),  # 1
    (2.921, 0.063, None),
    (0.0, 0.143, None),
    (-0.968, 0.347, 1.6337),
    (-0.549, 0.288, None),  # 5
    (-0.369, 0.455, 1.6337),
    (-0.341, 0.03, None),
    (-10.798, 0.408, 1.6337),
    (-7.949, 0.03, None),
    (26.806, 0.5, 1.6337),  # 10
    (0.332, 0.331, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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

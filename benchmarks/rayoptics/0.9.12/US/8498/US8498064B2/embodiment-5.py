"""Camera lens, 4 elements, 4.3 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    2: (-11.2, 0.0, 0.212, 0.0, -0.24, 0.0, 0.201, 0.0, -0.0834, 0.0),
    3: (9.49, 0.0, 0.0359, 0.0, -0.0942, 0.0, 0.109, 0.0, -0.0457, 0.0),
    4: (0.0, 0.0128, 0.0224, 0.000424, -0.0392, -0.0189, 0.0796, 0.0253, -0.0405, 0.0),
    5: (1.36, 0.00498, 0.0259, 0.0135, -0.00745, -0.00117, 0.0202, -0.0225, 0.0236, 0.0),
    6: (2.33, -0.0341, 0.0886, -0.11, 0.0151, -0.00328, 0.0203, 0.00151, -0.00852, 0.0),
    7: (-2.82, -0.117, 0.00698, 0.105, -0.112, 0.0268, -0.00342, 0.0124, 0.00285, -0.00432),
    8: (-10.0, -0.125, -0.174, 0.0993, 0.00863, 0.0043, -0.0034, -0.00181, -9.12e-05, 0.000233),
    9: (-3.88, -0.0253, -0.178, 0.148, -0.0354, -0.00547, 0.00188, 0.000817, -0.000244, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.171, None),  # 1
    (1.829, 0.767, 1.535),
    (-7.518, 0.03, None),
    (-38.943, 0.501, 1.635),
    (3.362, 0.817, None),  # 5
    (-5.65, 0.865, 1.535),
    (-1.983, 0.22, None),
    (3.026, 0.7, 1.535),
    (1.184, 0.35, None),
    (0.0, 0.15, 1.518),  # 10
    (0.0, 0.7, None),  # 11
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

"""Miniature camera lens, 5 elements, 5.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1427, -0.0050831, -0.049156, 0.14776, -0.28654, 0.24335, 0.0061936, -0.19246, 0.14443, -0.036215),
    2: (-15.3543, -0.021051, 0.47062, -1.514, 2.6058, -2.3305, 0.37934, 1.2175, -1.0586, 0.28001),
    3: (15.9674, -0.16582, 0.63167, -0.63059, -3.7578, 17.983, -37.348, 42.734, -26.117, 6.6695),
    4: (0.5003, -0.13459, 1.0824, -6.9271, 48.944, -228.63, 670.33, -1181.6, 1146.2, -468.13),
    6: (-49.3423, 0.28337, -0.85062, 9.577, -63.238, 259.29, -671.37, 1067.8, -951.52, 364.0),
    7: (-3.8148, 0.27743, 0.69732, -8.5855, 58.664, -248.63, 653.96, -1040.0, 915.21, -341.78),
    8: (13.8094, -0.055156, 0.33313, -0.88669, 1.2452, -1.0378, 0.52584, -0.15742, 0.025472, -0.001712),
    9: (-15.2678, -0.18112, 0.26031, -0.23144, 0.089406, -0.00023829, -0.016359, 0.0087611, -0.002131, 0.0001988),
    10: (-7.7297, -0.16394, -0.63485, 1.9621, -2.4127, 1.6417, -0.66581, 0.16083, -0.021441, 0.0012178),
    11: (-87.8402, -0.053694, -0.45152, 0.91128, -0.84585, 0.45951, -0.15479, 0.031903, -0.0036915, 0.00018385),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3581, 0.9127, 1.55),  # 1
    (-9.4374, 0.06, None),
    (4.5965, 0.24, 1.67),
    (1.56, 0.2556, None),
    (0.0, 0.0601, None),  # 5
    (-16.8909, 0.24, 1.55),
    (5.3774, 1.2833, None),
    (-6.5036, 0.5687, 1.65),
    (-4.5319, 0.1247, None),
    (-3.7922, 0.33, 1.54),  # 10
    (-26.349, 0.2719, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3931, None),  # 13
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

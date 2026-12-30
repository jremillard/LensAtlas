"""Miniature camera lens, 4 elements, 4.657 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-1.4116, 0.0099, 0.0109, 0.01462, -0.01412, 0.08967, -0.09587, 0.005602, 0.02426),
    2: (-1.0, 0.02339, 0.02099, 0.04303, -0.03106, 0.03492, -0.05519, 0.0597, -0.03311),
    3: (-46.37, 0.01551, 0.07732, -0.0671, 0.07834, -0.08522, -0.02303, 0.1698, -0.1117),
    4: (3.619, 0.04012, -0.08827, 0.2064, -0.1448, -0.06293, 0.05555, 0.09371, -0.06009),
    5: (-0.014, -0.01677, -0.01415, -0.0233, 0.05005, -0.01408, -0.02553, 0.009985, -0.0003206),
    6: (-11.91, -0.1314, -0.05879, 0.06573, -0.000606, -0.00558, -0.001344, 0.002911, 6.023e-05),
    7: (2.069, -0.2355, 0.02365, -0.00657, 0.01142, 0.01026, -0.001605, -0.0008718, -8.849e-05),
    8: (-10.99, -0.135, 0.0542, -0.04593, 0.02959, -0.01126, 0.0009974, 0.0007736, -0.0002348),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.705, 0.791, 1.51),  # 1
    (-9.858, 0.09, None),
    (-2000.0, 0.485, 1.614),
    (2.986, 0.849, None),
    (-7.516, 0.813, 1.531),  # 5
    (-1.848, 0.465, None),
    (-14.901, 0.475, 1.51),
    (1.886, 0.0, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.907928, None),  # 10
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

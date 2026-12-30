"""Ultra wide projection lens with a curved mirror, 6.05 mm, F/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-3.9295, 1.8059e-06, -2.0022e-09, -2.4871e-12, -1.9024e-15, 0.0, 1.8124e-19, 0.0, 0.0),
    3: (-8.75716, 0.0, 9.65845e-10, 0.0, 8.29949e-15, 0.0, -1.37529e-19, 0.0, 1.27873e-24),
    4: (-3.9295, 1.8059e-06, -2.0022e-09, -2.4871e-12, -1.9024e-15, 0.0, 1.8124e-19, 0.0, 0.0),
    8: (0.01974, 0.0, -5.48037e-07, 0.0, -5.44242e-09, 0.0, 7.89234e-12, 0.0, -1.65545e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -100.0, "mirror"),  # 1
    (-324.572, -15.0, 1.49744),
    (-198.369, 15.0, "mirror"),
    (-324.572, 265.143, None),
    (334.6, 6.603, 1.62602),  # 5
    (-253.315, 0.5, None),
    (-777.142, 2.559, 1.5251),
    (28.105, 17.648, None),
    (-34.777, 4.265, 1.79362),
    (166.767, 7.1, None),  # 10
    (-188.069, 12.752, 1.84888),
    (-45.463, 3.199, 1.53738),
    (-68.287, 0.107, None),
    (289.215, 23.329, 1.77121),
    (-75.944, 75.281, None),  # 15
    (0.0, 6.107, None),
    (278.502, 3.227, 1.7985),
    (2026.526, 31.639, None),
    (3967.637, 2.559, 1.84754),
    (57.898, 1.3, None),  # 20
    (58.173, 8.767, 1.48749),
    (-85.543, 0.107, None),
    (100.347, 2.559, 1.8061),
    (56.437, 2.816, None),
    (67.016, 8.203, 1.497),  # 25
    (-159.107, 0.107, None),
    (49.191, 9.268, 1.497),
    (-391.056, 5.0, None),
    (0.0, 35.5, 1.5168),
    (0.0, 23.0, 1.84666),  # 30
    (0.0, 1.0, 1.4601),
    (0.0, 0.7, 1.5168),
    (0.0, 0.1406682, None),  # 33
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

"""Miniature camera lens, 5 elements, 4.077 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.569959, 0.0, 0.01307924, 0.0, -0.002240533, 0.0, 5.268908e-05, 0.0, -3.171679e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-2.195278, 0.0, 0.01069621, 0.0, -0.0006353668, 0.0, -0.0006425006, 0.0, 6.384371e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.2140665, -0.00771908, 0.007459175, -0.01048332, 0.0009932959, 0.00265609, -0.008729591, 0.0003551581, 0.01078215, -0.0006774913, -0.007150484, -7.163043e-05, 0.002171119, 0.000115038, -0.0003953639),
    4: (21.8152, -0.01234242, -0.01405172, -0.02379714, -0.005468667, 0.002392662, 0.002835677, 0.001008447, -0.0006671577, 0.0004842607, -0.0002941906, -0.001006242, -0.0008761286, 0.0007945185, 0.0),
    6: (-0.2999322, 0.0, -0.06218916, 0.0, 0.04884543, 0.0, -0.01072817, 0.0, 0.01341251, 0.0, 0.002775216, 0.0, 0.0009189144, 0.0, -0.009332501),
    7: (0.858604, 0.0, -0.1216176, 0.0, 0.1462762, 0.0, -0.1087527, 0.0, 0.06945107, 0.0, -0.02546405, 0.0, 0.006697598, 0.0, -0.001552783),
    8: (-0.4524861, 0.0, -0.1214662, 0.0, 0.05167571, 0.0, -0.01870017, 0.0, 0.002861969, 0.0, 1.226838e-05, 0.0, -8.582969e-05, 0.0, 7.092426e-06),
    9: (-0.8699847, 0.0, -0.04230403, 0.0, 0.01064061, 0.0, 0.0005324833, 0.0, -0.0004349059, 0.0, -0.000434406, 0.0, 0.0001761149, 0.0, -1.947494e-05),
    10: (-4.063614, 0.0, -0.06958217, 0.0, 0.01035763, 0.0, 0.001748304, 0.0, -0.0003775779, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-4.416586, 0.0, -0.03973362, 0.0, -0.001128416, 0.0, 0.001618204, 0.0, -0.0001443459, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.2892, 0.5, 1.5339),  # 1
    (-17.9346, 0.1, None),
    (2.0103, 1.311, 1.5311),
    (-42.2797, 0.25, None),
    (0.0, 0.261, None),  # 5
    (-1.8005, 0.75, 1.6317),
    (-4.1309, 0.421, None),
    (1.5588, 0.618, 1.5311),
    (2.1414, 0.55, None),
    (1.6303, 0.5, 1.5311),  # 10
    (1.4423, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.332, None),  # 13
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

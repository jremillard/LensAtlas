"""Wide-angle lens, 7 elements, 0.79 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.039  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.8703, 0.001716, 0.00015262, -6.7409e-06, 1.8743e-06, -3.565e-08),
    2: (-0.8584, 0.0022693, 0.005683, 0.0010798, 0.0016469, 2.1724e-05),
    3: (0.2735, -0.029886, -0.010712, -0.0013421, -0.0029571, 0.0),
    4: (0.9109, 0.015877, -0.011268, 0.0036109, -0.0084881, 0.0),
    5: (5.2247, 0.0042088, 0.0037491, 0.007304, 0.0020876, 0.0),
    6: (-8.5561, 0.003182, 0.013259, 0.0078072, 0.0065239, 0.0),
    7: (0.4571, -0.012294, -0.0082805, 0.0, 0.0, 0.0),
    8: (2.5612, -0.040834, 0.038783, -0.0059181, 0.0018351, 0.0),
    9: (-50.935, -0.1578, -0.0022525, -0.025308, -0.050645, 0.0),
    10: (-7.9053, -0.010665, 0.073901, -0.033886, -0.066898, 0.0),
    11: (-10.132, -0.001776, 0.020956, 0.0095957, -0.072931, 0.0),
    12: (-1.8377, -0.064669, -0.036759, 0.0041141, -0.0023479, 0.0),
    13: (0.2233, -0.078994, 0.029373, 0.014383, 0.021908, 0.0),
    14: (0.0, -0.10668, -0.012308, 0.054386, -0.015946, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.7409, 0.25, 1.54),  # 1
    (0.9724, 0.7462, None),
    (1.7127, 0.1348, 1.55),
    (1.5874, 0.8067, None),
    (-3.1871, 1.5134, 1.67),  # 5
    (-3.8323, 0.7147, None),
    (1.9151, 0.5341, 1.55),
    (-2.7904, 0.2781, None),
    (3.3123, 0.26, 1.67),
    (1.0818, 0.0517, None),  # 10
    (1.2554, 0.8939, 1.54),
    (-1.1655, 0.2431, None),
    (-2.0231, 0.25, 1.67),
    (7.9581, 0.8233, None),  # 14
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

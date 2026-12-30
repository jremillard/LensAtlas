"""Miniature camera lens, 4 elements, 3.952 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.00134157, -0.0115552, -0.0972356, 0.164161, -0.169526, 0.0593581),
    4: (-3.6429, -0.0787313, -0.0813418, 0.0689382, -0.0135061, -0.00146313),
    5: (-2.20465, -0.119476, 0.102295, -0.0496877, 0.030896, -0.00823237),
    6: (-1.11107, 0.0310033, 0.0214144, -0.00226865, -0.00188014, 0.000446605),
    7: (-4.23704, -0.000816271, 0.00175735, -0.00191328, 0.000488327, -5.69413e-05),
    8: (-0.814983, -0.0299336, 0.00455187, -0.00139696, 0.000181788, -1.40282e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.913, 0.93, 1.6968),  # 1
    (346.379, 0.18, None),
    (-20.92, 1.2, 1.525),
    (-1.41, 0.32, None),
    (-0.566, 0.8, 1.583),  # 5
    (-1.702, 0.1, None),
    (1.248, 1.04, 1.525),
    (2.707, 0.75, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.2, None),  # 10
    (0.0, 0.4, 1.51633),
    (0.0, 0.448438, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

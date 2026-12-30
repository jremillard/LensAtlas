"""Infrared projection lens of three plastic lenses, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-16.858, 0.043414, -1.5241, 10.316, -36.201, 62.641, -42.202),
    3: (0.7535, 0.034694, -0.1472, 0.44315, -0.48058, 0.24363, 0.049871),
    4: (-0.85909, 0.0042785, -0.16306, 0.84942, -1.5491, 1.4671, -0.48101),
    5: (-1.027, 0.012799, -0.069857, 0.11359, -0.099126, 0.04237, -0.0066362),
    6: (-6.5932, 0.039003, -0.013108, 0.00062268, 0.00081689, -0.00019579, 1.3778e-05),
    7: (54.783, -0.042086, 0.035109, -0.017791, 0.0049103, -0.00068077, 3.7752e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.129, None),  # 1
    (-7.033, 1.025, 1.5257),
    (-1.429, 0.564, None),
    (-0.611, 0.954, 1.5257),
    (-0.996, 0.041, None),  # 5
    (2.913, 1.815, 1.5257),
    (-18.867, 1.793, None),  # 7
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
out["image"] = focus(lens)
print(json.dumps(out))

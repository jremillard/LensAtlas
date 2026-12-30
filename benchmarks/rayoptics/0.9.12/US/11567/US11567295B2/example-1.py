"""Wide-angle lens, 7 elements, 2.32 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-23.2094, -0.0012263, -0.0023126, -0.0010594, 0.00067679, -0.0001557, 1.7636e-05, -7.5313e-07),
    4: (-33.0533, 0.055978, -0.039373, 0.027506, -0.015167, 0.0057062, -0.0012376, 0.00011729),
    7: (3.541, -0.0067404, -0.047812, 0.15534, -0.37991, 0.48242, -0.3291, 0.090173),
    8: (-12.8428, -0.026023, 0.040654, -0.25468, 0.43676, -0.44107, 0.24144, -0.054829),
    9: (30.0, -0.064992, 0.16239, -0.50125, 0.78749, -0.74766, 0.39658, -0.086817),
    10: (-9.8226, -0.010675, 0.10169, -0.18354, 0.19636, -0.13057, 0.049964, -0.0081778),
    11: (21.8647, -0.045545, 0.075563, -0.1085, 0.11484, -0.073959, 0.025692, -0.0038699),
    12: (-12.6371, -0.034509, 0.025105, -0.0041761, -0.011033, 0.014361, -0.0058945, 0.00078788),
    13: (2.369, -0.1627, 0.048215, 0.0030547, -0.014744, 0.0070183, -0.0013162, 8.8359e-05),
    14: (-8.195, -0.090086, 0.040185, -0.012929, 0.0023546, -0.00022752, 8.8986e-06, 3.0959e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.9331, 0.8, 1.76),  # 1
    (2.3979, 1.5481, None),
    (8.0081, 0.6, 1.55),
    (4.3774, 0.2113, None),
    (6.0446, 2.4525, 1.84),  # 5
    (-6.0446, 0.2002, None),
    (3.036, 0.8373, 1.55),
    (-2.592, 0.035, None),
    (-49.1867, 0.4, 1.67),
    (2.1336, 0.3223, None),  # 10
    (8.023, 0.6598, 1.55),
    (-4.7114, 0.9757, None),
    (14.3669, 0.5, 1.55),
    (2.4306, 0.4268, None),
    (0.0, 0.21, 1.53),  # 15
    (0.0, 0.3196, None),  # 16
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

"""Camera lens, 11 elements, 1 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    9: (-1.0, -0.0018682513),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.37508, 0.156624, 1.67758),  # 1
    (1.81527, 0.229605, None),
    (5.13335, 0.251159, 1.70684),
    (-7.48648, 0.540079, None),
    (3.09067, 0.104627, 1.78831),  # 5
    (0.98321, 1.108094, None),
    (-1.05451, 1.006475, 1.60156),
    (-1.8955, 0.046315, None),
    (7.53207, 0.493897, 1.64987),
    (-3.57956, 0.003475, None),  # 10
    (2.2279, 0.464257, 1.57938),
    (8.61454, 0.346597, None),
    (4.03619, 0.144828, 1.80797),
    (1.76905, 0.327984, None),
    (25.48305, 0.118495, 1.80518),  # 15
    (1.85408, 0.543889, 1.49541),
    (-4.65393, 0.002205, None),
    (3.29999, 0.266631, 1.69932),
    (-139.3801, 0.002272, None),
    (2.08234, 0.382252, 1.60202),  # 20
    (0.0, 1.6703, None),  # 21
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

"""Camera lens, 6 elements, 3.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.984959, -0.004207, 0.000373, -0.000353, 0.0),
    4: (18.400288, 0.002266, -0.00016, 0.0, 0.0),
    6: (5.680808, 0.015847, 0.001601, -0.000682, 0.000239),
    7: (0.140001, 0.006007, -0.000822, -2e-06, 0.0),
    10: (0.075623, 0.001234, -0.001957, 0.000277, -1.3e-05),
    11: (-0.961879, -0.023497, 0.006347, -0.000885, 4.8e-05),
    12: (-1.913323, -0.024659, 0.007334, -0.000952, 4.4e-05),
    13: (-11.54384, -0.002763, 5.4e-05, 8.4e-05, -1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.113, 0.4, 1.7725),  # 1
    (2.167, 0.908, None),
    (14.248, 0.851, 1.6612),
    (-17.422, 0.962, None),
    (0.0, 0.225, None),  # 5
    (-4.909, 1.431, 1.5345),
    (-3.273, 0.1, None),
    (6.025, 1.574, 1.7433),
    (-7.126, 0.238, None),
    (-7.873, 0.625, 1.6428),  # 10
    (3.532, 0.1, None),
    (3.482, 1.876, 1.5345),
    (-6.445, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 3.263, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 0.15, None),  # 17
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

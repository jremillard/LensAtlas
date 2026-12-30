"""Miniature camera lens, 5 elements, 3.817 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6677, 0.0069401, 0.0024205, -0.044637, 0.019632, -0.0085167, -0.15462, 0.12156),
    2: (-433.37, -0.054797, -0.08942, 0.024258, -0.066732, 0.045657, 0.041137, -0.049494),
    3: (-50.643, -0.052079, -0.093434, 0.10738, -0.073691, 0.070797, 0.012386, -0.027316),
    4: (-0.58141, -0.017187, 0.023952, 0.06016, -0.081253, 0.07367, -0.0033502, -0.016693),
    5: (-1085.6, -0.016284, -0.01228, 0.018741, 0.0, 0.0, 0.0, 0.0),
    6: (199.42, -0.020834, 0.0056284, 0.00036947, 0.0, 0.0, 0.0, 0.0),
    7: (1.4629, 0.040029, -0.052821, 0.055559, -0.017417, 0.00033106, -0.00020623, 0.0011533),
    8: (-4.0994, -0.11206, 0.050696, -0.013617, 0.011581, -0.00083457, 3.468e-05, -0.0002004),
    9: (5.8812, -0.12595, 0.024112, 0.00036226, -0.00047267, 1.4286e-05, 1.4447e-05, -2.524e-06),
    10: (-6.0811, -0.069529, 0.019893, -0.005368, 0.00078527, -4.2012e-05, -3.8464e-06, 4.199e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.65614, 0.605, 1.5441),  # 1
    (-18.31289, 0.05, None),
    (6.4344, 0.34, 1.6355),
    (2.01053, 0.355, None),
    (56.03063, 0.38, 1.5441),  # 5
    (-18.67676, 0.34, None),
    (-2.37114, 0.52, 1.5441),
    (-0.78669, 0.07, None),
    (5.878, 0.475, 1.5441),
    (0.75939, 0.5, None),  # 10
    (0.0, 0.3, 1.5441),
    (0.0, 0.615, None),  # 12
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

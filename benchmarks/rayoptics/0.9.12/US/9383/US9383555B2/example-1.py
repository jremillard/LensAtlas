"""Camera lens, 6 elements, 4.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0045461595, -0.00046801135, -0.0005473311, -5.9052316e-05, 8.3853951e-05, 4.9787435e-05, -1.5545871e-05, 3.0333532e-06),
    7: (-1.0, 0.001579311, -0.0022626274, -0.00032644487, 0.00045376646, 0.00011092399, -6.091965e-05, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0049541018, 0.0038630852, -0.00020162564, -0.00014892261, -1.7330176e-06, 3.8453547e-05, 3.7180158e-07, -3.8938003e-06),
    10: (-1.0, -0.00035018449, 0.00084265693, -0.00027405436, -0.00033738862, -2.608223e-05, 0.00014375497, 0.0, 0.0),
    11: (-1.0, -0.0070343776, 0.001696023, -1.8416642e-05, -0.0016412146, -0.00052906671, 0.00049034938, 0.0, 0.0),
    12: (-1.0, -0.00451477, -0.0037940482, -0.0025909004, -0.00059928496, 3.5669815e-05, 8.5319892e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.0028, 1.00005, 1.5891),  # 1
    (3.1023, 1.72148, None),
    (9.5114, 3.00019, 1.883),
    (-5.4913, 2e-05, None),
    (0.0, 0.7, None),  # 5
    (-4.3687, 0.7, 1.6336),
    (11.0194, 0.15, None),
    (3.7836, 2.18923, 1.5339),
    (-5.161, 0.2, None),
    (47.8358, 1.80007, 1.5339),  # 10
    (-11.5322, 0.50036, None),
    (-8.838, 0.70002, 1.6336),
    (0.0, 3.0, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.41173, None),  # 15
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

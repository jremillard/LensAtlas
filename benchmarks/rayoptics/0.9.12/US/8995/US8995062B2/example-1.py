"""Compact projection lens f/1.58, 21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 933.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (7.414647, 6.7935284e-07, -8.2337152e-07, 1.9695232e-08, -2.9281562e-10, 2.1699396e-12, -6.9322994e-15),
    12: (0.0, 4.3682923e-05, -5.4593537e-07, 1.5209052e-08, -2.1390045e-10, 1.6428553e-12, -5.1973996e-15),
    16: (-431.4725, -0.00099371387, 6.1908039e-05, -2.0665653e-06, 3.9019349e-08, -3.8642184e-10, 1.5582046e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.48539, 5.23, 1.8348),  # 1
    (83.58183, 0.79, None),
    (71.37804, 1.47, 1.48749),
    (7.748367, 6.3, None),
    (0.0, 2.2, None),  # 5
    (-9.242815, 1.21, 1.84665),
    (20.02491, 5.97, 1.8348),
    (-16.7116, 0.53, None),
    (126.4536, 5.45, 1.8348),
    (-23.38616, 0.349776, None),  # 10
    (33.55407, 6.57, 1.53116),
    (-345.65, 2.215, None),
    (0.0, 17.5, 1.5168),
    (0.0, 0.08, None),
    (0.0, 3.63, 1.5445),  # 15
    (-24.38642, 2.0, None),
    (0.0, 0.7013211, 1.51633),
    (0.0, 0.0, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))

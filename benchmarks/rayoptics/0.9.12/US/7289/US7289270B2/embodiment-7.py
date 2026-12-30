"""Wide-angle projection lens with room for a mirror, 88.7 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-1.074, 0.096886, -0.0041778, 0.0025627, -0.001586, -0.0001734, 8.6412e-05, 6.5876e-06, 4.5323e-06, -1.6107e-06, 2.4838e-07, -1.513e-07, 2.5948e-08),
    2: (-0.4224, 0.085412, -0.0013977, -0.0013961, 0.0051023, -0.00022879, -0.00084912, -0.00018917, 6.5371e-06, 5.713e-05, 2.1605e-06, 1.5269e-06, -1.6619e-06),
    10: (0.0, 0.0053583, -0.00050042, -0.063243, 0.20726, -0.32285, 0.17207, 0.037605, 0.0025813, -0.10744, 0.057292, 0.0, 0.0),
    11: (0.0, 0.002062, -0.020907, 0.17092, -0.42399, 0.39867, -0.044104, -0.067401, -0.1878, 0.23043, -0.064771, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.1549, 0.847, 1.491),  # 1
    (-4.4133, 1.0947, None),
    (-26.1233, 0.2149, 1.6779),
    (2.4386, 6.2302, None),
    (11.0429, 0.7016, 1.804),  # 5
    (-11.608, 3.1052, None),
    (0.0, 1.3065, None),
    (0.0, 0.6211, None),
    (0.0, 0.6584, None),
    (1.9109, 0.2484, 1.491),  # 10
    (1.854, 0.3765, None),
    (5.5221, 0.1074, 1.8061),
    (1.7494, 0.7829, 1.48749),
    (-28.504, 0.3422, None),
    (4.0854, 1.2081, 1.497),  # 15
    (-2.8259, 0.9564, None),
    (0.0, 2.9686, 1.51633),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))

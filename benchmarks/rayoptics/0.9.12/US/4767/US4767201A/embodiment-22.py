"""Camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    5: (-0.171074, 4.92612e-05, 0.0, -4.88022e-06, -2.39993e-08, -7.78213e-10, -7.49195e-12, -6.60661e-14, -5.33783e-16, -3.81073e-18),
    9: (-0.225565, -0.000276275, 0.0, 5.53218e-07, -1.45347e-08, -1.9801e-10, -3.50886e-12, -4.5255e-14, 0.0, -5.55003e-18),
    10: (-0.313835, 0.00210215, 0.0, 1.53184e-06, 0.0, -3.92676e-10, 0.0, -7.08901e-13, 0.0, -3.34634e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.338, 8.33, 1.58913),  # 1
    (47.542, 3.23, None),
    (-63.764, 1.67, 1.84666),
    (60.832, 0.81, None),
    (92.977, 2.67, 1.492),  # 5
    (1212.959, 0.33, None),
    (74.073, 6.17, 1.69895),
    (-48.011, 21.79, None),
    (-15.396, 2.67, 1.492),
    (-22.856, 46.58, None),  # 10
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
                coefs=[0.0, *terms],  # starts with r^1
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

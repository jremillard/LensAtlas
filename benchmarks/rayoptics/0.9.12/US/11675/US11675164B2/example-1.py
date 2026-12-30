"""Wide-angle lens, 7 elements, 3.533 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.7316, -0.0039946, -0.0031571, 0.00011736, 3.5875e-05, 1.3417e-05, -1.9196e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.2005, -0.0043852, 0.0013618, 0.00019355, -0.00027316, 5.4196e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4162.5, 0.0, -0.0022433, 0.0, -0.0010045, 0.0, -0.00019488, 0.0, 0.00010316, 0.0, -1.4285e-06, 0.0, -8.4933e-06, 0.0, 1.2647e-06),
    6: (0.6703, 0.0, -0.0029101, 0.0, -0.00045019, 0.0, 1.1064e-05, 0.0, 3.8889e-06, 0.0, 1.1289e-06, 0.0, -1.4052e-06, 0.0, 2.0912e-07),
    11: (-2.3479, 0.0, -0.001517, 0.0, -0.00057959, 0.0, 0.00010902, 0.0, -1.4066e-05, 0.0, -2.187e-06, 0.0, 5.4863e-07, 0.0, -2.7483e-08),
    12: (-10.423, 0.0, -0.015667, 0.0, 0.0035997, 0.0, -0.00078549, 0.0, 0.00010941, 0.0, -9.0804e-06, 0.0, 3.2219e-07, 0.0, 1.4647e-09),
    13: (0.0, 0.013336, -0.0036467, -0.010586, 0.0014569, 0.0014807, -0.00029841, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0014941, -0.01454, -0.0039872, 0.0005304, 0.0007119, -0.00016466, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.575, 1.0, 1.7725),  # 1
    (2.304, 2.952, None),
    (4.486, 1.671, 1.72916),
    (5.636, 1.653, None),
    (55.769, 1.524, 1.82115),  # 5
    (-6.78, -0.198, None),
    (0.0, 0.506, None),
    (4.791, 1.911, 1.4971),
    (-6.565, 0.8, 1.94595),
    (12.632, 1.077, None),  # 10
    (5.478, 2.223, 1.58313),
    (-3.385, 0.706, None),
    (-17.785, 0.907, 1.58313),
    (3.514, 0.6, None),
    (0.0, 0.3, 1.5168),  # 15
    (0.0, 0.751, None),  # 16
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

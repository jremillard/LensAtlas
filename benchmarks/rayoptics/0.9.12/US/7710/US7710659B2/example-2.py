"""Zoom projection lens, 9 elements, focal length 1 to 1.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d5, d8, d15, d19
    1: (0.886, 0.505, 0.294, 0.042, 0.2759351),
    2: (0.734, 0.325, 0.472, 0.239, 0.2644839),
    3: (0.668, 0.222, 0.566, 0.313, 0.2628982),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.004867, 0.239, -3.712, 15.41, -36.0, 46.34, -30.48, 7.161),
    9: (0.0, 0.0, 2.234, 0.0, -10.26, 0.0, 32.97, 0.0, -66.97),
    10: (0.0, 0.0, 2.379, 0.0, -8.195, 0.0, 22.44, 0.0, -43.45),
}  # fmt: skip


def rows(d3, d5, d8, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.778, 0.072, 1.58913),  # 1
        (0.952, 0.008, 1.52771),
        (0.829, d3, None),
        (1.52, 0.216, 1.834),
        (-176.143, d5, None),  # 5
        (1.95, 0.24, 1.7725),
        (-3.909, 0.064, 1.69895),
        (3.961, d8, None),
        (-1.441, 0.08, 1.80348),
        (-3.307, 0.18, None),  # 10
        (-0.725, 0.058, 1.80517),
        (3.256, 0.341, 1.6779),
        (-0.974, 0.011, None),
        (33.841, 0.34, 1.497),
        (-1.312, d15, None),  # 15
        (4.547, 0.245, 1.834),
        (-3.438, 0.2, None),
        (0.0, 1.242, 1.51633),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))

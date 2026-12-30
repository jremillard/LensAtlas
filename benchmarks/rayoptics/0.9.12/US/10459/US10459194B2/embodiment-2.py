"""Infrared projection lens, 4 elements, 4.49 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.47373, 0.0058676, 0.15655, 0.058754, 0.098624, 0.0, 0.0),
    4: (-500.0, 0.48166, 1.3966, 0.19361, -3.5861, 0.0, 0.0),
    5: (11.269, 0.45659, 2.8239, 0.12858, -6.7087, -3.8747, 46.024),
    6: (-5.472, 0.61166, 2.3037, -4.2978, 37.456, 227.35, -694.18),
    7: (3.5847, -2.079, 12.453, -70.046, 845.22, -6906.2, 13841.0),
    8: (-2.3102, -0.11886, 10.168, 37.721, -76.68, -5337.4, 19116.0),
    9: (136.24, 0.017513, -0.76911, 4.3536, -6.9622, 8.1794, -7.2187),
    10: (-0.77606, -0.33955, 1.3941, -6.4229, 15.429, -17.176, 8.929),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.386, None),  # 1
    (0.0, -0.386, None),
    (0.967, 0.628, 1.6809),
    (-11.955, 0.05, None),
    (2.521, 0.307, 1.6112),  # 5
    (0.84, 0.433, None),
    (-0.958, 0.209, 1.6112),
    (0.798, 0.613, None),
    (-24.441, 0.561, 1.6112),
    (-0.867, 0.509, None),  # 10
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

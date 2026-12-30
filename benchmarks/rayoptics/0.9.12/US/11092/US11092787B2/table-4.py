"""Miniature camera lens, 6 elements, 1.33 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (7.726348, 0.0510462, -0.0206773, 0.00203725, -7.05481e-06),
    4: (1.153969, 0.109806, -0.0360369, 0.00569493, -0.00370407),
    7: (-0.15353, -0.0300304, -0.0807299, 0.16662, -0.365327),
    8: (0.124392, 0.066958, 0.0224207, -0.0999505, 0.0743262),
    9: (-5.248218, -0.0588396, 0.104213, -0.351254, 0.235933),
    10: (-99.0, 0.143695, 0.0286292, -0.0981307, 0.0442852),
    11: (-8.391231, -0.0380843, 0.00697263, 0.0112462, -0.00729159),
    12: (-0.648855, -0.106385, 0.0149738, 0.00479863, -0.00260948),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.76, 0.55, 1.72916),  # 1
    (2.3, 1.332, None),
    (10.85689, 0.75, 1.5441),
    (2.19861, 1.206, None),
    (16.224, 1.26, 1.834805),  # 5
    (-3.245, 0.2, None),
    (2.5252, 1.163, 1.5441),
    (-1.16609, 0.05, None),
    (-1.36748, 0.53, 1.651),
    (18.02593, 0.261, None),  # 10
    (2.03453, 0.622, 1.5441),
    (2.28924, 0.768958, None),
    (0.0, 0.11, 1.516798),
    (0.0, 0.343955, None),  # 14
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

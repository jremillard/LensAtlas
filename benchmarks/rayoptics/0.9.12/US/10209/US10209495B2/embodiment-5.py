"""Infrared lens, 4 elements, 2.833 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.9539, 0.15452, -0.18212, 0.10848, -0.20799, 0.18599, -0.23929),
    4: (-161.47, -0.040875, -0.16816, 0.086652, -0.46537, 0.82521, -0.54007),
    5: (1.4684, -0.037126, -0.73189, 0.91943, -0.23471, 1.0814, -1.0937),
    6: (-0.17741, 0.6218, -1.8226, 2.1507, -1.3277, 0.87852, -0.35864),
    7: (-13.206, 0.66147, -1.521, 1.8803, -1.9667, 1.4209, -0.43929),
    8: (-19.614, -0.16333, 0.29764, -0.32596, 0.080799, 0.056231, -0.024589),
    9: (-0.95041, -0.36499, 0.19174, -0.1048, 0.041133, -0.008532, 0.000685),
    10: (-0.81754, -0.33037, 0.12662, -0.04263, 0.008567, -0.000848, 1.6e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.121, None),  # 1
    (0.0, -0.121, None),
    (1.699, 0.461, 1.6235),
    (8.014, 0.502, None),
    (-2.079, 0.331, 1.6235),  # 5
    (-2.048, 0.21, None),
    (-1.289, 0.549, 1.6235),
    (-1.825, 0.125, None),
    (0.963, 0.58, 1.6235),
    (0.975, 0.63, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.41, None),  # 12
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

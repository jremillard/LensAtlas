"""Compact camera lens of three plastic lenses, f/3.4, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1154, 0.5139, -1.71, 76.32, 2940.0),
    2: (10.29, 4.678, -337.9, -3139.0, 450200.0),
    5: (0.5483, 6.432, -659.7, 60070.0, -2437000.0),
    6: (-0.2113, 8.971, -1.252, 104.8, -2112.0),
    7: (31.34, 0.1331, -0.4695, 4.197, -40.96),
    8: (55.7, -5.629, 16.33, -27.46, 60.4),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.295, 0.282, 1.525),  # 1
    (0.724, 0.0125, None),
    (0.0, 0.0104, None),
    (0.0, 0.0647, None),
    (-0.256, 0.2297, 1.525),  # 5
    (-0.366, 0.0209, None),
    (2.636, 0.2506, 1.525),
    (9.313, 0.0695, None),
    (0.0, 0.1044, 1.5),
    (0.0, 0.209, None),  # 10
    (0.0, 0.0001391879, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))

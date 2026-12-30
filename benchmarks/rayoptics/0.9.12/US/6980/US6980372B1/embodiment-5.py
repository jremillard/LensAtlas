"""Compact camera lens of three plastic lenses, f/3.4, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1493, 0.4282, 0.6175, -13.05, 4431.0),
    2: (9.585, 2.922, -140.9, 7790.0, -327400.0),
    5: (0.4477, 5.388, -352.5, 44690.0, -1992000.0),
    6: (-0.3852, 9.149, 3.84, 72.29, -2955.0),
    7: (27.23, 0.4776, -2.57, 6.475, -36.27),
    8: (-149.1, -5.198, 12.66, -6.554, -9.668),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.299, 0.2733, 1.525),  # 1
    (0.748, 0.0131, None),
    (0.0, 0.0109, None),
    (0.0, 0.0656, None),
    (-0.262, 0.2186, 1.525),  # 5
    (-0.362, 0.0219, None),
    (2.626, 0.2733, 1.525),
    (4.922, 0.0084, None),
    (0.0, 0.1271, 1.5),
    (0.0, 0.2542, None),  # 10
    (0.0, -0.001709256, None),  # 11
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

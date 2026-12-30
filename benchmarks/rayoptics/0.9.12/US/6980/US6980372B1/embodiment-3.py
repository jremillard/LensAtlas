"""Compact camera lens of three plastic lenses, f/3.4, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1085, 0.5752, -0.9986, 73.37, 2948.0),
    2: (10.41, 4.517, -316.3, -3377.0, 360500.0),
    5: (0.554, 5.756, -572.8, 48760.0, -1973000.0),
    6: (-0.2358, 8.365, 0.737, 100.6, -1699.0),
    7: (28.37, 0.08284, -0.8029, 3.318, -29.8),
    8: (25.13, -5.31, 13.91, -22.37, 41.14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.296, 0.279, 1.525),  # 1
    (0.738, 0.0129, None),
    (0.0, 0.0107, None),
    (0.0, 0.0665, None),
    (-0.257, 0.2253, 1.525),  # 5
    (-0.363, 0.0215, None),
    (2.596, 0.2682, 1.525),
    (5.926, 0.0509, None),
    (0.0, 0.1073, 1.5),
    (0.0, 0.2146, None),  # 10
    (0.0, -0.002491777, None),  # 11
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

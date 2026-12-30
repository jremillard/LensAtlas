"""Infrared projection lens of three plastic lenses, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.056  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-271.57, 0.38647, -53.816, 1210.3, -15206.0, 98941.0, -261480.0),
    3: (0.79206, 0.41079, -6.9747, 63.692, -198.13, 12.478, 649.76),
    4: (-0.62303, -1.2893, 0.90844, 109.98, -777.47, 2250.3, -2529.8),
    5: (-1.2592, -0.19781, -2.1376, 15.038, -43.836, 60.617, -32.932),
    6: (-500.02, 0.58242, -0.53947, -0.2236, 0.49685, 0.040492, -0.162),
    7: (5.9234, 0.0059071, 0.64507, -2.0498, 2.3596, -1.0034, 0.078511),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.03, None),  # 1
    (-3.741, 0.5, 1.6186),
    (-0.77, 0.336, None),
    (-0.428, 0.55, 1.6186),
    (-0.531, 0.03, None),  # 5
    (4.577, 0.682, 1.6186),
    (-3.808, 0.714, None),  # 7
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

"""Infrared projection lens of three plastic lenses, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-250.0, 0.059422, -1.6749, 10.662, -36.201, 62.483, -42.883),
    3: (1.7266, 0.012908, -0.17616, 0.4319, -0.48091, 0.23516, 0.012135),
    4: (-0.80731, -0.036435, -0.16382, 0.83822, -1.5848, 1.4484, -0.44527),
    5: (-1.0586, 0.011904, -0.070862, 0.11196, -0.09969, 0.042519, -0.0065074),
    6: (-6.6014, 0.039863, -0.013235, 0.00046853, 0.00080739, -0.00018755, 1.2425e-05),
    7: (29.578, -0.03929, 0.035114, -0.017851, 0.0048945, -0.0006872, 3.8428e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.12, None),  # 1
    (-8.849, 0.978, 1.6186),
    (-2.012, 0.653, None),
    (-0.682, 0.888, 1.6186),
    (-1.035, 0.042, None),  # 5
    (3.439, 1.602, 1.6186),
    (-20.159, 2.054, None),  # 7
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

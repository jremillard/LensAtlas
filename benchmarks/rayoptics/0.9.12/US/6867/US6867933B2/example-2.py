"""Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2.8, 66 degrees, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0207349, -0.00311203, 0.000645668, -2.93473e-05),
    2: (0.0, -0.0904865, -0.0199061, 0.011552, -0.00200661),
    3: (0.0, -0.00430515, -0.00646436, -0.00408943, 0.00301034),
    4: (0.0, 0.0802177, 0.021715, -0.0239666, 0.020808),
    9: (0.0, -0.00516148, 0.00629471, -0.00131571, 0.000144411),
    10: (0.0, -0.0582037, 0.00988067, -0.00114654, 9.81833e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.319, 2.014, 1.493),  # 1
    (1.923, 0.641, None),
    (1.642, 1.0, 1.493),
    (9.08, 0.518, None),
    (0.0, 0.469, None),  # 5
    (19.707, 0.773, 1.7985),
    (3.347, 1.658, 1.67249),
    (-5.187, 0.729, None),
    (-25.519, 1.598, 1.493),
    (6.344, 0.8, None),  # 10
    (0.0, 0.3, 1.5168),
    (0.0, 0.502, None),  # 12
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
out["bf"] = focus(lens)
print(json.dumps(out))

"""Projection lens for a television tube, 84.945 mm, six lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.806323, -3.777e-08, -3.712e-10, 5.264e-14, 6.079e-18),
    2: (3.278113, -7.632e-10, -4.493e-10, 1.08e-13, -9.151e-18),
    4: (-2.063868, -4.495e-08, -6.479e-11, -5.953e-14, -6.089e-18),
    5: (-1.655792, -8.561e-10, -1.072e-10, -1.307e-14, -1.48e-17),
    9: (-27.86604, 2.701e-09, 7.241e-10, 1.455e-13, -1.516e-16),
    10: (2.923127, 1.398e-06, 2.932e-10, 6.441e-13, -1.491e-16),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (84.9019, 8.0, 1.4915),  # 1
    (111.08697, 33.169216, None),
    (0.0, 0.0, None),
    (-114.4248, 6.0, 1.4915),
    (-119.39778, 1.478004, None),  # 5
    (67.95746, 20.332182, 1.6),
    (-119.65643, 3.5, 1.64648),
    (-292.7793, 15.020598, None),
    (489.82938, 8.0, 1.4915),
    (-193.21574, 33.0, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (0.0, 14.1, 1.5399),
    (-350.0, -0.35, None),  # 14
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

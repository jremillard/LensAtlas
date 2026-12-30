"""Miniature camera lens, 4 elements, 4.64 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (6.048, -0.023202, 0.015183, -0.014985, 0.0, 0.0),
    2: (50.0, -0.0069514, 0.018138, 0.0, 0.0, 0.0),
    3: (50.0, -0.054124, 0.019003, 0.0041615, 0.0, 0.0),
    4: (-16.561, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (20.025, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.5143, -0.053921, 0.017254, -0.0038568, 0.00057881, -8.7763e-06),
    7: (-2.1331, -0.082782, 0.018921, -0.0021964, 6.8121e-05, 4.4022e-06),
    8: (-3.9004, -0.04889, 0.0099901, -0.0012833, 7.7385e-05, -1.7338e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.521, 0.73, 1.58913),  # 1
    (-32.328, 0.73, None),
    (-10.204, 0.68, 1.583),
    (3.166, 0.27, None),
    (10.407, 1.81, 1.5318),  # 5
    (-1.263, 0.1, None),
    (2.854, 0.75, 1.583),
    (1.022, 1.0, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.655829, None),  # 10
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

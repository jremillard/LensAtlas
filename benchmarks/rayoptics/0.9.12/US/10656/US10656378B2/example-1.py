"""Wide-angle lens, 5 elements, 0.93 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.001548087, -0.01771412, 0.008041703, -0.001646977, 0.0001647444, -6.491633e-06),
    4: (-10.4, 0.2336991, -0.09614101, 0.01168752, 0.0, 0.0, 0.0),
    5: (0.0, 0.111954, 0.005558553, -0.01555787, 0.002861995, -2e-16, 0.0),
    6: (0.0, 0.1003553, -0.01645894, 0.02440992, 0.0, 0.0, 0.0),
    10: (0.0, -0.04806784, -0.1172421, 0.1129415, -0.08265675, 0.0, 0.0),
    11: (0.0, 0.002241104, -0.03769237, 0.01371282, -0.007167589, 0.001537473, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.0636, 1.0, 1.744),  # 1
    (2.8886, 2.9813, None),
    (28.0, 0.5, 1.544),
    (1.8, 0.287, None),
    (7.4239, 2.0713, 1.661),  # 5
    (30.5101, 1.0668, None),
    (0.0, 0.3597, None),
    (2.0779, 1.691, 1.553),
    (-1.7978, 0.05, None),
    (-1657.81, 0.773, 1.661),  # 10
    (27.3866, 0.3302, None),
    (0.0, 0.61, 1.517),
    (0.0, 1.2488, None),  # 13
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

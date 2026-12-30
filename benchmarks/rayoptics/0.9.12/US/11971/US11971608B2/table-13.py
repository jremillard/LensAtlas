"""Camera lens, 7 elements, 8.44 mm, f/4.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.42  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.1953, 0.00081699, -5.3448e-05, 1.1829e-06, -1.3164e-08, 1.1968e-10),
    2: (-1.7777, 0.0015885, -9.3414e-05, 1.3828e-06, -7.0601e-08, 5.3157e-11),
    9: (0.1786, 1.9528e-05, 9.712e-08, -1.1842e-08, 2.243e-10, -3.468e-12),
    12: (73.4567, 0.0004086, 2.9432e-06, -3.1098e-07, 1.8866e-08, -1.0747e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.9, 1.78, 1.81),  # 1
    (3.7, 8.15, None),
    (-15.4, 3.1, 1.49),
    (15.0, 3.84, 1.88),
    (-42.7, 0.1, None),  # 5
    (0.0, 0.1, None),
    (18.3, 2.0, 1.62),
    (-26.5, 0.19, None),
    (12.0, 3.2, 1.62),
    (-13.2, 1.85, 1.76),  # 10
    (6.6, 3.0, 1.74),
    (46.0, 2.7, None),
    (0.0, 0.55, 1.52),
    (0.0, 2.1, None),
    (0.0, 0.4, 1.52),  # 15
    (0.0, 2.0, None),  # 16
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))

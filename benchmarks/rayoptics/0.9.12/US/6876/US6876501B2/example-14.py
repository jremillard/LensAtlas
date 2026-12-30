"""Blue-laser disc optics with beam expander, NA 0.85, example 14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 5
EPD = 0.077  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-59.802056, 0.000492931, 0.000170031, 5.31438e-05, -7.36216e-05, 0.0, 0.0, 0.0),
    2: (1.007642, 0.000107648, 0.000132326, -1.51895e-06, -4.81466e-05, 0.0, 0.0, 0.0),
    5: (-0.110336, -0.00606085, -0.00128275, -0.000542297, -0.000100527, -3.10215e-06, 1.39738e-08, -8.24879e-06),
    6: (105.4694, 0.00729587, -0.00189725, 0.000480216, -0.00210959, 0.000607924, 0.0, 0.0),
    7: (-0.193622, 0.0188729, -0.0173007, 0.114561, -0.1429, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-23.299, 1.0, 1.66845),  # 1
    (5.211, 0.5, None),
    (5.564, 1.2, 1.52491),
    (-10.751, 3.0, None),
    (1.87, 1.7, 1.52491),  # 5
    (21.104, 0.6, None),
    (0.916, 1.1, 1.52491),
    (0.0, 0.15, None),
    (0.0, 0.1, 1.6195),  # 9
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_obj"] = focal_length(build(ROWS[4:8], first=5))
out["image"] = focus(lens)
print(json.dumps(out))

"""Infrared projection lens of three plastic lenses, f/2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.882, 0.094076, -44.931, 884.43, -11009.0, 72510.0, -190950.0),
    3: (0.63574, 0.39398, -3.3618, 33.334, -167.67, 224.46, 897.64),
    4: (-0.63032, -1.1936, -7.2354, 72.604, -490.93, 1624.1, -1784.8),
    5: (-0.79835, -0.23674, -1.2366, 8.7894, -31.535, 48.237, -25.17),
    6: (12.824, 0.3389, -0.29319, 0.045279, 0.23967, -0.20516, 0.045873),
    7: (-29.15, -0.2734, 0.91826, -1.5009, 1.5116, -0.78095, 0.14602),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (-1.544, 0.447, 1.6186),
    (-0.681, 0.478, None),
    (-0.519, 0.401, 1.6186),
    (-0.649, 0.035, None),  # 5
    (6.028, 0.794, 1.6186),
    (-1.953, 0.743, None),  # 7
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

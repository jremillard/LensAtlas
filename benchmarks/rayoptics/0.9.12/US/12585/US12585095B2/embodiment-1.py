"""Small fast projection lens f/1.1, 4.6 mm, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.6703, -0.001138, 0.0032, -0.001843, 0.0004352, -5.124e-05, 0.0),
    2: (-5.0, -0.00524, 0.0008058, -0.001171, 0.0002268, -1.784e-05, 0.0),
    3: (-0.886, 0.06397, -0.01751, 0.02478, -0.008481, 0.0009646, 0.0),
    4: (-2.581, -0.06725, 0.02759, 0.002443, -0.0003322, -0.0003589, 7.537e-05),
    5: (-0.3236, -0.02686, 0.006547, -0.001784, 0.0003428, -4.961e-05, 3.278e-06),
    6: (-5.494, -0.03663, 0.01173, -0.002885, 0.0003926, -3.093e-05, 1.087e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.83, 1.44, 1.545),  # 1
    (35.036, 1.636, None),
    (-1.05, 0.431, 1.636),
    (-1.181, 0.065, None),
    (3.547, 1.445, 1.636),  # 5
    (4.383, 0.931, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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

"""Camera lens, 7 elements, 10.39 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, 0.0102926, -0.0223331, 0.021097, -0.0137107, 0.00433469, -0.000499539, 0.0, 0.0),
    10: (0.0, 0.0101369, -0.0134981, 0.0134718, -0.00817785, 0.00244157, -0.000249052, 0.0, 0.0),
    11: (-34.4235, 0.00036509, -0.0131612, 0.0147395, -0.00661143, 0.00144729, -0.000137858, 0.0, 6.72689e-07),
    12: (-3.08794, 0.0454234, -0.0469366, 0.0271741, -0.00952789, 0.00188545, -0.000171551, 0.0, 7.65261e-07),
    13: (-47.2297, 0.0557242, -0.0362984, 0.0128857, -0.00340402, 0.000648527, -8.43606e-05, 6.89276e-06, -2.63594e-07),
    14: (-19.8741, 0.0169037, -0.0210859, 0.0131038, -0.00543361, 0.0013877, -0.000211629, 1.7676e-05, -6.17168e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.704, 0.29, 1.5927),  # 1
    (4.905, 0.08, None),
    (5.13, 1.22, 1.91082),
    (-29.778, 0.32, None),
    (0.0, 0.92, None),  # 5
    (5.703, 1.26, 1.8707),
    (-8.099, 0.18, 1.76182),
    (5.381, 0.68, None),
    (-21.874, 0.63, 1.535),
    (-135.199, 1.97, None),  # 10
    (-5.817, 1.59, 1.535),
    (-5.05, 0.18, None),
    (6.415, 1.77, 1.535),
    (8.812, 4.558337, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

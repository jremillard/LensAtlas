"""Wide-angle projection lens f/1.6, 13.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.69  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.9540754, -0.00013386013, 2.3599201e-07, -8.0963531e-10, 7.8958509e-12, -4.1255848e-14, 7.840875e-17),
    2: (-1.174114, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.00027523436, -6.1926126e-06, 3.0932596e-07, -9.3925953e-09, 1.3114542e-10, -6.8564554e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.759585, 2.654092, 1.53116),  # 1
    (5.728749, 6.776198, None),
    (15.52823, 2.665589, 1.64049),
    (11.40413, 5.400266, None),
    (20.59942, 5.011797, 1.90679),  # 5
    (24.288, 3.488573, 1.72),
    (-22.41484, 2.290683, 1.5588),
    (21.21493, 5.162702, None),
    (0.0, 4.58174, None),
    (-18.11202, 1.853676, 1.84665),  # 10
    (30.93641, 5.26255, 1.717),
    (-16.72721, 0.05295922, None),
    (145.7545, 4.0, 1.8348),
    (-41.14966, 0.02247284, None),
    (22.16669, 4.133519, 1.48656),  # 15
    (-117.6083, 3.093871, None),
    (0.0, 17.5, 1.5168),
    (0.0, 0.08, None),
    (0.0, 3.63, 1.4883),
    (-39.56962, 2.0, None),  # 20
    (0.0, 0.7, 1.51633),
    (0.0, 0.0, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))

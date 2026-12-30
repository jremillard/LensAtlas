"""Dot projector lens, 4 lenses, 4.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1472, 0.77309, -1.2329, 1.5965, 6.2851, -13.052, 0.0, 0.0),
    2: (0.0, 0.94646, 5.7194, -104.54, 1091.2, -5616.3, 12871.0, -10593.0),
    3: (0.0, 0.81481, 16.495, -1210.5, 25863.0, -299700.0, 1683700.0, -3432500.0),
    4: (-12.1134, 3.9765, -26.956, 273.56, -3521.5, 32010.0, -161610.0, 343950.0),
    5: (-60.0, -0.35554, 2.6437, -15.112, 79.214, -234.34, 357.95, -219.81),
    6: (4.365, -0.02367, -3.0676, 34.836, -195.11, 577.65, -839.85, 480.62),
    7: (4.1869, -0.02865, -1.8915, 17.194, -84.513, 217.53, -274.57, 133.78),
    8: (-0.2863, -0.02226, -0.01416, -0.46485, 2.4129, -6.283, 7.6431, -3.5857),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8613, 0.6183, 1.6337),  # 1
    (8.1437, 0.4999, None),
    (-0.5712, 0.28, 1.6337),
    (0.8594, 0.4945, None),
    (-2.6071, 0.3805, 1.526),  # 5
    (-1.7515, 0.05, None),
    (-2.126, 0.5068, 1.86),
    (-1.0716, -0.4615, None),
    (0.0, 0.0, None),  # 9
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

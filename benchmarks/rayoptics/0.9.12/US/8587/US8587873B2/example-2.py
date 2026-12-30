"""Wide-angle projection lens f/1.54, 8.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.43  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.111658, -7.5343876e-06, 6.3058096e-08, -1.482186e-09, 9.7548956e-12, -3.1755985e-14, 3.1913846e-17),
    2: (-0.3972219, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.00075946205, -1.4937719e-05, 3.8628325e-07, -8.5121653e-09, 1.1157475e-10, -6.0077909e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.39568, 2.654092, 1.53116),  # 1
    (7.792699, 6.0, None),
    (42.97717, 2.665589, 1.64049),
    (13.56337, 3.195455, None),
    (25.75888, 3.0, 1.90679),  # 5
    (-90.84121, 3.488573, 1.72),
    (-44.65395, 2.290683, 1.5588),
    (187.893, 6.298913, None),
    (0.0, 1.222442, None),
    (-26.79933, 1.853676, 1.84665),  # 10
    (18.17384, 5.26255, 1.717),
    (-16.63497, 0.05295922, None),
    (171.8864, 4.0, 1.8348),
    (-51.51854, 0.1, None),
    (23.83816, 4.133519, 1.48656),  # 15
    (-56.96615, 1.61142, None),
    (0.0, 17.5, 1.5168),
    (0.0, 0.08, None),
    (0.0, 3.63, 1.4883),
    (-16.86296, 2.0, None),  # 20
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

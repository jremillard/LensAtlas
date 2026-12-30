"""Wide-angle lens, 17 elements, 9.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.5636, 7.8427e-06, -5.7179e-08, -1.7445e-10, 4.1395e-13),
    5: (-1.5636, 7.8427e-06, -5.7179e-08, -1.7445e-10, 4.1395e-13),
    8: (-3.4604, -6.0804e-05, -3.8043e-08, -8.5317e-10, 6.4739e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (46.021, 3.0, 1.83481),  # 1
    (29.874, 6.55, None),
    (33.5, 2.47, 1.74443),
    (13.772, 0.03, 1.55389),
    (13.772, 8.5, None),  # 5
    (163.146, 2.0, 1.603),
    (23.114, 4.87, None),
    (37.114, 0.5, 1.55389),
    (181.741, 1.8, 1.7725),
    (22.751, 6.91, None),  # 10
    (25.47, 1.8, 1.83481),
    (11.762, 9.47, 1.6398),
    (-33.113, 2.05, None),
    (-71.189, 1.31, 1.83481),
    (10.601, 4.79, 1.6398),  # 15
    (-62.129, 2.5, None),
    (0.0, 2.5, None),
    (54.894, 4.07, 1.57501),
    (-13.69, 2.0, 1.83481),
    (37.498, 0.53, None),  # 20
    (34.587, 4.28, 1.5168),
    (-14.289, 3.5, None),
    (-58.212, 0.8, 1.83481),
    (29.361, 4.99, 1.49782),
    (-24.803, 0.1, None),  # 25
    (52.219, 7.0, 1.49782),
    (-16.177, 1.0, 1.834),
    (-25.249, 39.58, None),  # 28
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

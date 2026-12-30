"""Small fisheye lens, 5 elements, 0.48 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.0725, 0.006017, -6.593e-06, -2.872e-06, 1.703e-08),
    4: (-1.9106, 0.01443, 0.002026, 0.0001312, -3.617e-05),
    6: (-0.6051, -0.009441, -0.004057, 0.001013, -9.762e-05),
    10: (-0.9132, -0.1158, 0.5043, -0.8537, 0.0),
    11: (-1.7112, 0.1911, -0.1687, 0.8176, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.435, 0.8, 1.5251),  # 1
    (5.798, 2.749, None),
    (48.856, 0.6, 1.5251),
    (1.482, 1.496, None),
    (-11.157, 0.7, 1.5251),  # 5
    (1.579, 0.234, None),
    (2.503, 4.3, 1.9068),
    (3.628, 0.05, None),
    (0.0, 0.05, None),
    (0.952, 1.626, 1.5891),  # 10
    (-1.219, 0.698, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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

"""Camera lens, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.1655, 0.00028523, 3.1698e-06, -5.1944e-22, -4.3444e-27),
    18: (2.4119, 0.0032268, 2.677e-17, 5.3881e-24, -3.9492e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.838, 1.413, 1.517),  # 1
    (7.266, 3.335, None),
    (13.49, 0.754, 1.729),
    (3.574, 3.683, None),
    (-8.539, 0.706, 1.517),  # 5
    (4.975, 0.376, None),
    (7.076, 2.451, 1.834),
    (-7.076, 0.143, None),
    (-5.969, 4.709, 1.517),
    (-5.404, 0.387, None),  # 10
    (0.0, 0.094, None),
    (4.554, 2.039, 1.603),
    (-3.375, 0.471, 1.699),
    (4.66, 0.278, None),
    (11.998, 1.129, 1.729),  # 15
    (670.707, 1.923, None),
    (7.053, 2.864, 1.514),
    (-8.936, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.057, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

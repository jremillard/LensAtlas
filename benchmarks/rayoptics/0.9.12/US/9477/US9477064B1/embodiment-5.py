"""Camera lens, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.97317, -0.00031359, -1.1772e-16, 1.0499e-22, -2.0882e-27),
    18: (1.9906, 0.00012641, 6.4602e-18, -5.5228e-24, -8.8553e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (28.484, 1.5, 1.491),  # 1
    (21.829, 1.324, None),
    (14.54, 0.8, 1.729),
    (3.484, 3.412, None),
    (-7.956, 0.75, 1.517),  # 5
    (4.221, 0.496, None),
    (6.734, 2.42, 1.834),
    (-6.734, 0.135, None),
    (-5.596, 3.881, 1.517),
    (-4.996, 0.1, None),  # 10
    (0.0, 0.1, None),
    (5.05, 2.133, 1.603),
    (-3.424, 0.5, 1.699),
    (4.924, 0.358, None),
    (18.288, 1.236, 1.729),  # 15
    (-38.49, 1.321, None),
    (8.467, 3.717, 1.514),
    (-9.596, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 1.218, None),  # 20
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

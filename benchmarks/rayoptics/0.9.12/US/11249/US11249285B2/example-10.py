"""Camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00059809, 4.1441e-05, -2.1599e-07, 1.7352e-07),
    7: (0.0, 0.00086123, 0.00012398, -1.5108e-06, 4.8596e-07),
    10: (-3.47412, -0.00070013, 4.1364e-05, -1.3516e-06, 7.821e-09),
    11: (-0.37462, 0.00025236, -2.2811e-05, 8.7553e-07, -7.9318e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.42, 2.16, 1.51633),  # 1
    (3.272, 2.67, None),
    (-4.48, 2.96, 1.816),
    (-6.267, 0.2, None),
    (0.0, 0.1, None),  # 5
    (7.179, 2.2, 1.80809),
    (-74.076, 0.32, None),
    (-21.777, 1.2, 1.95906),
    (8.121, 0.1, None),
    (6.818, 3.66, 1.59522),  # 10
    (-5.072, 7.92, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.12, None),  # 13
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

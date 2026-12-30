"""Projection television lens with liquid cooling, 90.34 mm F/1, lens 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.429961, -8.40169e-07, -7.7645e-10, 3.51328e-13, -3.82801e-17),
    2: (-3.3351539, -1.11543e-06, 5.31625e-10, -2.1062e-13, 4.81196e-17),
    3: (-959.82674, 2.58831e-06, 5.51215e-10, -3.56294e-13, 5.36534e-17),
    4: (10.354769, 1.80263e-06, 7.19625e-11, -1.18864e-13, 7.75962e-18),
    7: (22.120667, -5.4563e-07, -1.2545e-10, 1.70354e-14, -1.41437e-17),
    8: (-3630.1763, -1.25638e-06, 1.51585e-10, -1.90122e-13, 3.04799e-17),
    9: (-15.3, -4.18973e-07, 1.51153e-09, -1.11826e-12, -1.08743e-16),
    10: (0.0, 1.58758e-06, 2.05251e-09, -9.15005e-13, 4.99999e-17),
    11: (0.0354248, -1.33128e-06, 1.27556e-09, -6.55222e-13, 3.0402e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (114.56, 8.874, 1.49334),  # 1
    (299.87, 17.162, None),
    (-866.97, 9.2, 1.49334),
    (-239.7, 5.0793, None),
    (71.114, 22.7, 1.59137),  # 5
    (-378.83, 2.737, None),
    (-287.97, 4.0, 1.5889),
    (4000.0, 9.3, None),
    (613.06, 8.4, 1.49334),
    (-344.07, 30.312, None),  # 10
    (-54.393, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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

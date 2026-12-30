"""Projection system with three curved mirrors, 8 lenses, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    13: (14.68, 1.616e-06, 8.492e-10),
    14: (-0.3806, 1.692e-07, -1.487e-09),
    17: (1.494, 3.147e-07, -4.813e-09),
    18: (-0.1119, -4.463e-08, -2.543e-09),
    19: (-1.044, 3.448e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 40.0, 1.516),  # 1
    (0.0, 0.95, None),
    (61.06, 3.1, 1.713),
    (-129.4, 11.97, None),
    (38.17, 3.5, 1.606),  # 5
    (52.89, 7.52, None),
    (42.53, 6.27, 1.595),
    (-33.38, 1.49, 1.883),
    (37.82, 5.57, None),
    (0.0, 7.12, None),  # 10
    (154.34, 4.36, 1.497),
    (-49.4, 7.1, None),
    (82.03, 7.41, 1.595),
    (-40.78, 5.23, None),
    (-25.18, 3.11, 1.883),  # 15
    (-55.6, 11.24, None),
    (-51.32, 4.75, 1.654),
    (-33.57, 204.98, None),
    (-86.27, -115.47, "mirror"),
    (242.44, 109.86, "mirror"),  # 20
    (300.61, -886.9, "mirror"),  # 21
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

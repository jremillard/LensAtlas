"""Compact infrared telescope lens with two mirrors and a relay, 203 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A6, A8, A10
    3: (-0.76482, 0.0, 0.0, 0.0),
    4: (-4.05731, 8.78183e-08, -3.80453e-12, -5.47686e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.15, 2.54, 2.212),  # 1
    (54.61, 42.672, None),
    (-96.774, -39.624, "mirror"),
    (-33.81756, 27.61234, "mirror"),
    (-6.09854, 1.6002, 2.607),  # 5
    (-5.1562, 0.54102, None),
    (8.2296, 1.27, 2.212),
    (4.56692, 5.66166, None),
    (33.7947, 2.159, 2.607),
    (-17.27454, 6.99516, None),  # 10
    (0.0, 1.016, 4.004),
    (0.0, 1.524, None),
    (0.0, 1.016, 4.004),
    (0.0, 10.414, None),  # 14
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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

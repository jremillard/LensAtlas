"""Camera lens for extended depth of focus, base lens, 1.6 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.081  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, -0.01707, 0.2018, -0.2489, 0.6095, -0.3912),
    2: (0.0, 0.0, -1.103, 0.1747, 0.5534, -4.64),
    3: (0.0, 0.3551, -2.624, -5.929, 30.3, -63.79),
    4: (0.0, 0.8519, -0.9265, -1.117, -1.843, -54.39),
    5: (0.0, 0.0, 1.063, 11.11, -73.31, 109.1),
    6: (0.0, 0.0, -7.291, 39.95, -106.0, 116.4),
    7: (0.0, 0.5467, -0.608, -3.59, 10.31, -7.759),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8531869, 0.2778449, 1.37),  # 1
    (0.7026177, 0.4992371, 1.62),
    (0.5827148, 0.1476905, 1.37),
    (1.07797, 0.3685015, 1.62),
    (2.012126, 0.6051814, 1.37),  # 5
    (-0.93657, 0.1480326, 1.62),
    (4.371518, 0.2153112, 1.37),  # 7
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))

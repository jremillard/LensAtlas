"""Infrared lens, 4 elements, 4.491 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.08116, -0.0086497, -0.0060209, 0.0098734, -0.016709, 0.0080128),
    3: (-7.4271, 0.039108, -0.044722, 0.004557, 0.070047, -0.047047),
    5: (-49.678, -0.021013, -0.041191, -0.20905, 0.39413, -0.11814),
    6: (-11.307, -0.036265, -0.1327, 0.29832, -0.48983, 0.40681),
    7: (-54.696, -0.34334, 0.52882, -0.87206, 0.76893, -0.39038),
    8: (-0.37927, 0.0082219, 0.0048017, 0.060831, -0.039802, 0.0047576),
    9: (-0.053525, -0.11857, 0.077436, -0.018065, 0.00178, -5.2416e-05),
    10: (-1.5617, -0.10495, 0.038599, -0.01041, 0.0014348, -7.4041e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.372, 0.843, 1.5364),
    (2.606, 0.162, None),
    (0.0, 0.105, None),
    (4.095, 0.35, 1.6162),  # 5
    (4.839, 0.433, None),
    (-2.66, 0.389, 1.6162),
    (-1.938, 0.573, None),
    (-4.383, 0.663, 1.6162),
    (6.96, 0.895, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.075, None),  # 12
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

"""Wide-angle lens, 7 elements, 1.216 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-2.77345, -0.00869299, 0.000640902, -1.84432e-05, 2.66558e-07, 0.0, 0.0),
    4: (-1.37298, 0.00700751, 0.0215555, -0.0166384, 0.00607196, -0.00114461, 9.08834e-05),
    5: (-0.673669, -0.0229936, -0.00325541, 0.00282193, -0.000202837, -1.34352e-05, 3.55056e-23),
    6: (-1.93923, -0.0150364, 0.00154529, 0.000656925, -0.000114482, 2.89897e-06, 3.55056e-23),
    10: (154.327, 0.0119846, -0.0181563, 0.00598018, -0.000703437, -1.53803e-05, 3.55056e-23),
    11: (-0.568372, 0.123446, -0.081268, 0.0227669, -0.00263734, 5.60579e-05, 3.55056e-23),
    12: (-0.568372, 0.123446, -0.081268, 0.0227669, -0.00263734, 5.60579e-05, 3.55056e-23),
    13: (-13.7037, -0.0289921, 0.00738479, -0.00102766, 6.56013e-05, 1.3139e-20, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.8944, 0.9, 1.8042),  # 1
    (4.9232, 1.6104, None),
    (2.4616, 0.8, 1.53345),
    (0.9605, 2.842, None),
    (-3.0092, 1.4, 1.65521),  # 5
    (-2.4688, 0.5557, None),
    (0.0, 0.3623, None),
    (6.6507, 1.8, 1.618),
    (-3.1427, 0.2, None),
    (-28.4478, 0.7, 1.65521),  # 10
    (1.998, 0.005, 1.56732),
    (1.998, 2.66, 1.53345),
    (-3.1843, 1.3396, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.125, None),  # 15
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

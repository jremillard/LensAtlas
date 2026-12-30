"""Camera lens, 7 elements, 33.53 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.83768e-06, -5.74184e-09, 1.37624e-11, 0.0, 0.0),
    4: (0.0, 3.56356e-06, -8.14309e-09, 1.8014e-11, 0.0, 0.0),
    12: (0.0, -0.000177536, 7.5291e-07, -2.20433e-09, 3.38511e-12, -1.40735e-15),
    13: (0.0, -0.000129198, 4.72083e-07, -9.75986e-10, 1.04486e-12, -4.30655e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-34.075, 2.7, 1.65412),  # 1
    (113.073, 1.07, None),
    (36.667, 9.04, 1.85135),
    (-47.289, 6.97, None),
    (0.0, -0.44, None),  # 5
    (44.314, 7.13, 1.7725),
    (-43.91, 1.24, 1.95906),
    (50.551, 3.25, None),
    (986.796, 1.33, 1.51742),
    (30.657, 10.58, 1.95375),  # 10
    (-91.045, 12.06, None),
    (-35.618, 3.25, 1.5311),
    (62.751, 2.14, None),
    (0.0, 1.35, 1.51633),
    (0.0, 0.29, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

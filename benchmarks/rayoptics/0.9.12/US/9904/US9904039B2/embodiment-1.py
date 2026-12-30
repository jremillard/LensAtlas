"""Near-infrared lens, 4 elements, 5.093 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.99783, 0.000561679, -0.00446319, 0.000709092, 0.000514565, -3.13089e-06),
    2: (0.0, 0.00251396, 0.00263154, -0.00023023, 0.000107719, 0.000445165),
    3: (2.06045, 0.0149677, 0.00450403, -0.0012028, -0.00164943, 0.00085225),
    4: (0.0, 0.0155519, 0.00600661, -0.000288119, -0.000893666, 0.00443272),
    6: (18.1205, -0.0544221, -0.0122054, -0.0425276, 0.0454063, -0.0343335),
    7: (-2.6389, -0.0058536, -0.013512, 0.000338004, -0.00228701, 0.000744277),
    8: (0.0, 0.074966, -0.021762, -0.00195723, 0.00103275, 0.000416999),
    9: (0.0, 0.0156278, -0.0173922, 0.000707543, 0.000837928, -0.000136094),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.30411, 0.447, 1.5267),  # 1
    (3.58473, 0.093, None),
    (2.45814, 0.784, 1.5808),
    (6.84903, 0.18, None),
    (0.0, 1.317, None),  # 5
    (-4.94095, 0.972, 1.6178),
    (-3.80651, 0.424, None),
    (-1.76386, 0.333, 1.5267),
    (-7.0, 0.1, None),
    (0.0, 0.21, 1.5098),  # 10
    (0.0, 0.54, None),  # 11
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

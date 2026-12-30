"""Camera lens, 4 elements, 4.62 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (30.941, -0.042034, -0.0113374, -0.0190511, 0.0, 0.0),
    2: (0.135971, -0.00478147, -0.000747998, -0.000983205, 0.0, 0.0),
    3: (-0.659894, 0.0438158, 0.00809796, 0.00533414, 0.0, 0.0),
    5: (-3.23815, -0.0504236, 0.0194768, -0.00478251, 0.000822955, -6.25846e-05),
    6: (-4.62711, -0.0156563, 0.00313815, -0.000928166, 0.000128099, -1.02368e-05),
    7: (-6.32956, -0.0109488, 0.000820999, -0.000102748, -4.96748e-06, 5.93535e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.561, 1.4, 1.525),  # 1
    (-1.704, 0.61, None),
    (-1.067, 0.7, 1.583),
    (-9.575, 1.42, 1.525),
    (-1.324, 0.15, None),  # 5
    (3.004, 0.75, 1.583),
    (1.608, 1.24, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.708558, None),  # 11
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

"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    2: (0.0347226, 0.000156933, 0.0, 3.64147e-07, 1.04115e-09, -1.82768e-11, -4.66723e-13, -7.46477e-15, -1.0291e-16, -1.3234e-18),
    3: (-0.0113649, 0.00308014, 0.0, -7.50059e-07, -1.75167e-07, 3.54366e-09, 1.44689e-10, 3.29891e-12, 6.56684e-14, 1.26464e-15),
    8: (-1.14811, 0.00100135, -5.21808e-06, -5.21873e-06, -2.10519e-07, 7.28388e-10, 4.91285e-11, -1.08772e-11, -1.40019e-13, -7.24171e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.319, 8.33, 1.60311),  # 1
    (55.604, 3.24, None),
    (-54.142, 1.62, 1.84666),
    (97.828, 3.64, None),
    (73.446, 6.33, 1.62004),  # 5
    (-47.656, 21.79, None),
    (-17.234, 2.59, 1.51633),
    (-28.121, 46.03, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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

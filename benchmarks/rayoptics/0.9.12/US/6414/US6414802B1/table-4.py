"""Compact plastic camera lens, f = 10 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.025922, 0.002042, -0.000232, 0.000238),
    2: (0.0, 0.015826, -0.000156, 0.000365, -5.1713e-05),
    4: (0.0, 0.001478, -0.0005, 5.3849e-05, -1.3072e-06),
    5: (0.0, 0.003161, 0.001368, -0.000325, 2.6057e-05),
    6: (-1.0, 0.032196, -0.004592, 0.000323, -7.2973e-06),
    7: (0.0, 0.026643, -0.003928, 0.000316, -1.1361e-05),
    8: (0.0, -5.367e-05, 0.000288, -2.8108e-05, 4.8652e-07),
    9: (0.0, 0.002044, -0.000103, 1.4479e-05, -6.6382e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.981542, 0.956852, 1.492067),  # 1
    (-2.437039, 0.094142, None),
    (0.0, 2.527223, None),
    (4.55125, 3.503587, 1.492067),
    (-5.535989, 0.667224, None),  # 5
    (-2.557747, 0.517987, 1.590088),
    (-7722.9, 1.338772, None),
    (35.060881, 2.90445, 1.492067),
    (-4.739874, 3.277058, None),
    (0.0, 1.0, 1.518721),  # 10
    (0.0, 3.287032, None),  # 11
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

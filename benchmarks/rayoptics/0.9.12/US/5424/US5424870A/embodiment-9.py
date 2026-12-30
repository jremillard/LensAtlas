"""Zoom lens, 8 elements, 36.2 to 80 mm, f/3.4 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.6, 12.038, 8.308836),
    2: (7.282, 5.508, 22.537791),
    3: (9.711, 1.111, 41.939089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.69863, -8.4652e-06, 7.667e-08, -1.9173e-10, 0.0, 0.0),
    2: (-2.2553, 1.3095e-06, 5.3216e-08, 1.8505e-10, 0.0, 0.0),
    4: (-0.00328, 1.6742e-05, -6.1345e-08, -1.0736e-10, 0.0, 0.0),
    5: (0.2553, -7.3465e-05, 2.2796e-07, 3.5112e-10, 0.0, 0.0),
    8: (5.2363, 0.00011247, 3.7573e-07, 2.8943e-08, 0.0, 0.0),
    10: (-3.4562, 2.4416e-05, -8.958e-08, -8.0088e-10, 0.0, 0.0),
    14: (0.0, 1.4089e-05, -2.1346e-07, 7.0425e-09, -7.4575e-11, 2.7418e-13),
    16: (-0.41264, 6.6498e-06, -9.6584e-09, 1.3853e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (63.134, 1.5, 1.76182),  # 1
        (29.954, 1.0, None),
        (16.655, 3.2, 1.5168),
        (-415.982, d4, None),
        (-61.836, 1.093, 1.801),  # 5
        (18.314, 1.539, None),
        (47.492, 3.492, 1.71736),
        (-19.669, 3.795, None),
        (54.224, 1.695, 1.7985),
        (17.656, 1.492, None),  # 10
        (36.784, 3.974, 1.51728),
        (-13.659, 0.0, None),
        (0.0, d13, None),
        (-22.287, 2.699, 1.70055),
        (-17.077, 3.418, None),  # 15
        (-12.256, 1.799, 1.67),
        (-181.256, d17, None),  # 17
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

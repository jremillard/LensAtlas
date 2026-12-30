"""Zoom lens, 3 elements, 1.81 to 4.46 mm, f/2.84 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.09  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (4.331, 0.6, 0.356, 0.866383),
    2: (3.043, 0.623, 0.857, 0.866383),
    3: (1.402, 0.836, 1.663, 0.866383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00294614, 0.0017993, -0.000251304, 7.35198e-05),
    2: (0.0, -0.0203793, 0.00640211, -0.0133303, 0.00149379),
    3: (-0.336534, -0.00443602, -0.0314828, 0.00400059, -0.0596606),
    4: (-3.4072, 0.00260252, -0.0233845, -0.0437045, -0.0103127),
    5: (0.0, 0.131225, -0.0900002, 0.00197618, 0.154858),
    6: (0.0, 0.207066, 0.0384006, -0.00232683, 0.226322),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (9.084, 0.45, 1.5247),  # 1
        (1.38, d2, None),
        (1.487, 0.98, 1.5247),
        (-2.007, d4, None),
        (-1.982, 0.4, 1.607),  # 5
        (12.175, d6, None),
        (0.0, 0.55, 1.517),
        (0.0, 0.4, None),
        (0.0, 0.4, 1.517),
        (0.0, d10, None),  # 10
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

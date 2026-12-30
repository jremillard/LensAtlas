"""Zoom lens, 3 elements, 1.77 to 4.36 mm, f/2.86 to 4.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.089  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (4.685, 0.447, 0.787, 0.431097),
    2: (3.239, 0.451, 1.276, 0.431097),
    3: (1.4, 0.59, 2.097, 0.431097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0179138, -0.00866436, 0.00144295, -5.78286e-05),
    2: (0.0, 0.0230304, -0.0123879, -0.00754553, 0.00152176),
    3: (-0.192438, -0.0452768, -0.059638, 0.0453506, -0.137558),
    4: (-0.63841, 0.0236462, -0.0690051, -0.0670726, 0.0332103),
    5: (0.0, 0.177263, -0.158128, -0.344872, 0.578867),
    6: (0.0, 0.284342, -0.140979, 0.229327, -0.0579137),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (11.076, 0.45, 1.5247),  # 1
        (1.573, d2, None),
        (1.41, 0.95, 1.5247),
        (-1.915, d4, None),
        (-2.327, 0.4, 1.607),  # 5
        (4.631, d6, None),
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

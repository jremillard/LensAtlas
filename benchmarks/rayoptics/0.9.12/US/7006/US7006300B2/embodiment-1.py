"""Zoom lens, 6 elements, 1 to 3.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.367, 0.533, 0.149),
    2: (0.035, 2.763, 0.149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.161, 0.1934, -0.4855, 8.441, -17.73),
    7: (-0.00207, 0.7847, -1.026, 27.4, -57.97),
    11: (-5.34e-05, -0.3222, 0.9232, -1.141, 0.7107),
    12: (7.36e-05, -0.2215, 0.7558, -0.8862, 0.5572),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (9.7436, 0.1488, 1.8083),  # 1
        (1.0067, 0.4043, None),
        (1.1541, 0.1826, 1.845),
        (1.4246, d4, None),
        (0.0, 0.0233, None),  # 5
        (0.768, 0.5226, 1.5084),
        (-11.7732, 0.0233, None),
        (1.518, 0.4144, 1.842),
        (-0.8656, 0.265, 1.8103),
        (0.7471, d10, None),  # 10
        (2.2452, 0.3258, 1.5084),
        (-1.9751, 0.2051, None),
        (0.0, 0.1026, 1.5168),
        (0.0, d14, None),  # 14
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
print(json.dumps(out))

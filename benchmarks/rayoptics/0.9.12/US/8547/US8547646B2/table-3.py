"""Zoom lens, 6 elements, 4.63 to 25 mm, f/3.41 to 6.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.706, 4.2423, 2.1609),
    2: (6.0276, 9.4317, 1.95),
    3: (0.61, 22.6106, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.000320181, -4.12425e-08, 2.09251e-07, -4.27566e-09),
    4: (-1.0, -0.000612973, 3.18862e-06, 1.61835e-07, -7.19243e-09),
    5: (-3.636493, 0.00181246, -8.1833e-05, 1.03039e-06, -1.01967e-07),
    6: (-1.0, 0.00034584, -1.62244e-05, 4.82313e-07, -1.81589e-07),
    11: (-1.0, -0.000346772, -2.87908e-06, 3.83205e-06, -2.18277e-08),
    12: (-1.0, -9.1825e-05, 2.48768e-05, -3.56957e-07, 1.43644e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (96.19787, 0.5, 1.886172),  # 1
        (6.69173, 1.49991, None),
        (9.19681, 1.527165, 2.0988),
        (12.78361, d4, None),
        (5.46607, 1.339579, 1.58913),  # 5
        (-29.44015, 0.1, None),
        (7.16448, 1.450219, 1.865187),
        (-9.06671, 0.4, 1.678397),
        (3.19571, 0.7, None),
        (0.0, d10, None),  # 10
        (-36.45094, 1.617502, 1.5312),
        (-7.95532, d12, None),
        (0.0, 0.3, 1.516798),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.516798),  # 15
        (0.0, 0.5, None),  # 16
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

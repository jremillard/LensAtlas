"""Zoom lens, 9 elements, 6.61 to 44.55 mm, f/3.26 to 5.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17
    1: (0.7, 13.25, 0.1, 2.89, 5.43),
    2: (6.81, 7.94, 0.49, 11.43, 3.5),
    3: (13.68, 1.68, 0.96, 12.41, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1738e-05, -2.24608e-08, 2.75549e-10, -2.05321e-12),
    4: (0.0, -9.11156e-05, 8.78426e-06, -1.22764e-07, 5.28096e-10),
    5: (0.0, -0.000385803, 4.49285e-06, 2.22686e-07, -3.14604e-09),
    11: (0.0, -0.00078065, -1.15675e-05, -4.74312e-07, 2.42119e-07),
    12: (0.0, 0.000650113, 9.15799e-07, 7.50956e-08, 3.30091e-07),
    16: (0.0, 0.000291274, -5.9547e-06, -2.42391e-06, 8.28202e-08),
    17: (0.0, 0.000244954, -2.01991e-05, -1.8155e-06, 6.89403e-08),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (24.02, 0.8, 1.92286),  # 1
        (16.572, 3.08, 1.6935),
        (-68.334, d3, None),
        (-21.83, 0.9, 1.83481),
        (8.126, 1.0, None),  # 5
        (12.507, 2.01, 1.92286),
        (-160.265, 0.44, None),
        (-27.89, 0.65, 1.883),
        (21.047, d9, None),
        (0.0, 0.14, None),  # 10
        (5.061, 2.2, 1.497),
        (-13.544, d12, None),
        (7.03, 1.95, 1.51633),
        (49.126, 0.69, 1.6668),
        (3.499, d15, None),  # 15
        (23.559, 2.01, 1.6935),
        (-26.698, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.37, None),  # 21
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))

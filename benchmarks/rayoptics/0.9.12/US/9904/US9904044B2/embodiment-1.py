"""Zoom lens, 16 elements, 18.5 to 80 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d9, d11, d18, d21, d29
    1: (58.51, 0.64, 0.4, 17.21, 0.5, 43.570323),
    2: (29.34, 16.69, 13.52, 15.02, 2.68, 43.578597),
    3: (1.77, 5.01, 52.78, 0.23, 17.48, 43.5682),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.48534, 1.7164e-06, 8.41226e-11, -2.56285e-13, 2.79463e-16, -4.19689e-20),
    10: (-7.08167, -6.61607e-07, 2.90014e-09, -4.66899e-11, 2.03286e-13, -3.43592e-16),
    11: (1.64127, -1.04152e-06, 2.33336e-09, -3.26813e-11, 1.53684e-13, -2.80962e-16),
}  # fmt: skip


def rows(d6, d9, d11, d18, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (81.541, 2.0, 1.51633),  # 1
        (27.668, 29.11, None),
        (-106.43, 2.21, 1.8),
        (61.512, 3.3, None),
        (69.81, 4.46, 1.84666),  # 5
        (1314.349, d6, None),
        (62.618, 1.5, 1.8),
        (34.394, 7.04, 1.563839),
        (-104.184, d9, None),
        (77.774, 5.13, 1.43875),  # 10
        (-75.732, d11, None),
        (0.0, 1.84, None),
        (-43.859, 1.0, 1.603112),
        (26.489, 2.68, 1.784696),
        (522.448, 1.05, None),  # 15
        (-70.742, 1.0, 1.696797),
        (65.636, 2.64, None),
        (0.0, d18, None),
        (81.328, 8.34, 1.53775),
        (-19.512, 1.0, 1.567322),  # 20
        (-44.224, d21, None),
        (52.647, 1.0, 1.517417),
        (22.309, 5.93, 1.6779),
        (-316.191, 0.47, None),
        (61.102, 1.42, 1.762001),  # 25
        (21.416, 3.78, None),
        (23.336, 8.4, 1.43875),
        (-28.213, 1.0, 1.834807),
        (-201.209, d29, None),  # 29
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

"""Zoom lens, 12 elements, 4.11 to 140.28 mm, f/3.01 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d22
    1: (1.027, 39.736, 6.292, 6.295, 2.50576),
    2: (23.596, 11.108, 6.678, 23.628, 2.514636),
    3: (45.275, 1.918, 15.559, 27.861, 2.486187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -5.0672659e-05, -8.096314e-09, -6.4752836e-09, -8.1677878e-12),
    12: (0.0192, -4.1532358e-05, 2.1860484e-07, -1.4205445e-08, 2.2199007e-10),
    16: (0.0, 2.8338729e-05, -1.3228681e-05, 5.9833721e-07, -2.004057e-08),
    17: (0.0, 0.00018633951, -1.0061279e-05, 4.7437869e-07, -1.5522887e-08),
}  # fmt: skip


def rows(d5, d10, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (73.999, 1.413, 1.90366),  # 1
        (35.944, 4.685, 1.497),
        (-1956.105, 0.1, None),
        (36.812, 3.972, 1.62229),
        (272.976, d5, None),  # 5
        (-851.086, 0.6, 1.91082),
        (7.856, 6.249, None),
        (-30.245, 0.6, 1.883),
        (15.542, 2.266, 2.00272),
        (-101.708, d10, None),  # 10
        (0.0, 1.15, None),
        (10.265, 3.28, 1.7433),
        (-32.346, 4.797, 1.834),
        (6.533, 2.51, 1.618),
        (201.541, 0.769, None),  # 15
        (39.369, 1.411, 1.53048),
        (160.826, d17, None),
        (17.301, 2.488, 1.57098),
        (-27.438, 1.0, 1.90366),
        (124.407, d20, None),  # 20
        (0.0, 0.6, 1.5168),
        (0.0, d22, None),  # 22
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

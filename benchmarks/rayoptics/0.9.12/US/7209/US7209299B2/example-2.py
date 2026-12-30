"""Zoom lens, 16 elements, 24.72 to 116.5 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.1554, 19.4169, 2.5228, 16.8651, 38.511438),
    2: (21.811, 6.5437, 15.6452, 3.7427, 51.634387),
    3: (34.7047, 2.6783, 18.5267, 0.8612, 54.515944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-7.2822, 4.4929e-06, 7.4142e-10, -4.2168e-11, 1.1193e-13, 7.0252e-18),
    18: (0.0063, -9.6879e-07, 2.1207e-08, -3.8609e-10, 2.7728e-12, 0.0),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (187.4154, 1.9, 1.84666),  # 1
        (60.4398, 7.1, 1.755),
        (809.3772, 0.1, None),
        (51.111, 4.9, 1.816),
        (131.22, d5, None),  # 5
        (122.647, 0.2, 1.55389),
        (122.647, 1.15, 1.83481),
        (13.7545, 6.5, None),
        (-54.5024, 0.9, 1.83481),
        (40.4384, 0.1, None),  # 10
        (26.0771, 5.35, 1.78472),
        (-26.6656, 0.13, None),
        (-25.0155, 0.9, 1.83481),
        (-9999.0, d14, None),
        (32.4485, 0.8, 1.805182),  # 15
        (18.3178, 4.6, 1.497),
        (-31.0784, 2.0, None),
        (27.2189, 2.2, 1.5168),
        (143.4442, d19, None),
        (-69.6687, 2.5, 1.84666),  # 20
        (-19.9954, 0.1, None),
        (-19.1927, 0.8, 1.83481),
        (95.9919, d23, None),
        (172.0254, 6.0, 1.497),
        (-25.0691, 0.1, None),  # 25
        (73.9596, 4.9, 1.48749),
        (-45.895, 4.2246, None),
        (-22.809, 1.1, 1.84666),
        (-68.9305, d29, None),  # 29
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

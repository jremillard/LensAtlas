"""Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.35  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d24, d31
    1: (36.75134, 2.1, 13.52469, 3.0, 2.4, -0.0003014232),
    2: (10.47951, 7.73013, 7.89458, 2.74156, 8.28852, -0.0005108894),
    3: (3.0, 13.62471, 2.0, 3.14885, 13.77585, -0.0008094201),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 1.7182e-05, -1.9444e-07, 0.0),
    12: (0.0, -8.0315e-06, -2.8569e-08, -2.3674e-11),
    23: (0.0, -1.2957e-05, 6.4404e-08, -3.1086e-10),
}  # fmt: skip


def rows(d8, d13, d19, d22, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (89.3117, 6.0, 1.7725),  # 1
        (-647.7642, 0.2, None),
        (34.6031, 1.5, 1.7725),
        (12.8763, 8.3, None),
        (-29.0939, 1.5, 1.60311),  # 5
        (24.5673, 6.0, None),
        (20.3537, 3.5, 1.84666),
        (21.067, d8, None),
        (-73.872, 0.9, 1.84666),
        (137.3763, 5.0, 1.56384),  # 10
        (-22.2244, 0.2, None),
        (23.9564, 5.0, 1.6968),
        (-52.6886, d13, None),
        (0.0, 2.7647, None),
        (-23.1171, 2.5, 1.80518),  # 15
        (-14.0414, 1.0, 1.56384),
        (49.9769, 2.0, None),
        (-37.0848, 1.0, 1.6968),
        (288.8888, d19, None),
        (-49.2028, 1.2, 1.84666),  # 20
        (24.5909, 5.0, 1.618),
        (-16.7878, d22, None),
        (24.1755, 4.5, 1.6935),
        (656.8776, d24, None),
        (0.0, 17.0, 1.51633),  # 25
        (0.0, 1.0, None),
        (0.0, 1.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.52249),
        (0.0, 1.3405, None),  # 30
        (0.0, d31, None),  # 31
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
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

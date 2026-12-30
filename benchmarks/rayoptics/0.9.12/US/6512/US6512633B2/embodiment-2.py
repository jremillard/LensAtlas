"""Camera lens, 13 elements, 235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (1e10, 2.39, 16.33),
    2: (1774.95, 11.331, 7.39),
}

ASPHERES = {  # surface: K, A4, A6
    21: (0.0, 6.4731e-07, -4.5499e-10),
    22: (0.0, 3.4257e-08, -4.77374e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (104.188, 12.746, 1.4952),  # 1
        (-195.766, 0.335, None),
        (96.53, 11.551, 1.4952),
        (-1140.836, 3.0, None),
        (-219.508, 2.947, 1.6942),  # 5
        (114.371, 62.136, None),
        (-5074.082, 1.992, 1.65446),
        (-342.859, 1.075, None),
        (65.7, 3.186, 1.60331),
        (127.711, d10, None),  # 10
        (-581.189, 5.178, 1.71736),
        (-56.751, 1.474, 1.60311),
        (97.769, 3.0, None),
        (-171.507, 1.354, 1.67),
        (70.351, d15, None),  # 15
        (0.0, 1.0, None),
        (180.137, 2.5, 1.6968),
        (-285.988, 2.0, None),
        (50.754, 6.0, 1.5817),
        (-76.544, 1.2, 1.80741),  # 20
        (-242.222, 1.144, None),
        (95.286, 4.0, 1.7725),
        (36.589, 5.0, None),
        (-55.333, 2.0, 1.7106),
        (-45.886, 7.392, None),  # 25
        (0.0, 1.434, 1.5168),
        (0.0, 62.666085, None),  # 27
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

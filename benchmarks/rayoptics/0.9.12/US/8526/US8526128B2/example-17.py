"""Camera lens, 8 elements, 18.3 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d9, d16
    1: (1e10, 5.92, 13.94),
    2: (200.0, 5.37, 15.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 2.745e-05, -1.449e-06, 1.891e-08, -1.165e-10, 2.814e-13, 0.0, 0.0, 0.0),
    2: (-0.4204, 7.192e-05, -2.089e-06, 4.543e-08, -9.522e-10, 1.209e-11, 3.593e-14, -2.15e-15, 1.34e-17),
    16: (-0.1779, 0.0001026, 1.606e-07, 7.347e-09, -9.187e-11, 4.297e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (31.11, 0.9, 1.5891),  # 1
        (9.52, 3.7, None),
        (32.0, 1.8, 1.883),
        (136.59, 3.4, None),
        (-19.48, 0.7, 1.6989),  # 5
        (165.05, 0.1, None),
        (35.25, 2.7, 1.883),
        (-25.61, 2.2, None),
        (0.0, d9, None),
        (19.71, 3.9, 1.883),  # 10
        (-12.32, 0.7, 1.6727),
        (20.23, 3.5, None),
        (-12.16, 0.8, 1.8467),
        (-40.98, 0.1, None),
        (105.45, 3.6, 1.8014),  # 15
        (-16.04, d16, None),
        (0.0, 2.5, 1.5168),
        (0.0, 0.502522, None),  # 18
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

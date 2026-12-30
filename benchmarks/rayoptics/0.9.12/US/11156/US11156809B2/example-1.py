"""Lens for one eye of a stereo endoscope, 10 elements, 2.004 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (27.0, 0.41, 1.66),
    2: (49.0, 0.92, 1.15),
    3: (109.0, 1.43, 0.64),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00344251, 0.000678741),
    6: (0.0, -0.000926457, 0.0),
    10: (0.0, -0.00239432, -4.61608e-05),
    18: (0.0, 0.00414838, 0.000289674),
    20: (0.0, 0.00273075, -0.000143734),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.54, 1.76823),  # 1
        (0.0, 0.33, None),
        (0.0, 0.54, 1.8061),
        (4.508, 0.76, None),
        (-3.795, 0.38, 1.7432),  # 5
        (5.082, 0.41, None),
        (13.931, 1.13, 1.883),
        (-3.163, 0.3, 1.56384),
        (-22.034, 0.47, None),
        (8.643, 0.87, 1.883),  # 10
        (-11.714, 0.55, None),
        (0.0, 0.56, None),
        (19.694, 0.38, 1.84666),
        (3.021, 1.14, 1.883),
        (-6.629, 0.33, None),  # 15
        (-21.997, 0.33, 1.84666),
        (3.013, 1.09, 1.883),
        (-12.587, d18, None),
        (-7.252, 0.41, 1.8061),
        (-5.308, d20, None),  # 20
        (0.0, 0.44, 1.51633),
        (0.0, 0.02, 1.51),
        (0.0, 0.44, 1.61061),
        (0.0, 0.0, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))

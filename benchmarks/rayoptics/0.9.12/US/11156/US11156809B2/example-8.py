"""Lens for one eye of a stereo endoscope, 11 elements, 2.001 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (32.0, 0.44, 1.59),
    2: (49.0, 0.91, 1.12),
    3: (75.0, 1.38, 0.65),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00385858, -0.000144437),
    6: (0.0, 0.00010777, 0.0),
    10: (0.0, -0.0032392, -0.000127041),
    18: (0.0, 0.00233721, 0.000268218),
    20: (0.0, 0.00281925, -0.000442669),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.54, 1.76823),  # 1
        (0.0, 0.32, None),
        (0.0, 0.54, 1.8061),
        (4.835, 0.75, None),
        (-2.906, 0.38, 1.7432),  # 5
        (8.364, 0.41, None),
        (11.998, 1.28, 1.90525),
        (-2.518, 0.3, 1.8061),
        (-21.745, 0.22, None),
        (13.248, 0.54, 1.883),  # 10
        (-7.12, 0.48, None),
        (0.0, 0.59, None),
        (20.218, 0.38, 1.84666),
        (3.373, 1.29, 1.883),
        (-7.247, 0.43, None),  # 15
        (-30.128, 0.32, 1.84666),
        (2.567, 1.07, 1.883),
        (-12.528, d18, None),
        (-6.187, 0.4, 1.80625),
        (-5.035, d20, None),  # 20
        (8.595, 0.54, 1.883),
        (0.0, 0.43, 1.51633),
        (0.0, 0.02, 1.51),
        (0.0, 0.43, 1.61061),
        (0.0, 0.0, None),  # 25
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

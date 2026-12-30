"""Camera lens, 7 elements, 17.35 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.81  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (1e10, 1.83, 14.32),
    2: (154.7, 11.25, 4.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-0.004, -4.79269e-05, 1.82002e-07, -4.99154e-10),
    11: (-0.001, 1.0643e-05, 9.8906e-08, 0.0),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (34.037, 1.14, 1.48749),  # 1
        (9.032, 2.58, None),
        (22.452, 2.47, 1.834),
        (-21.023, 0.71, 1.56732),
        (54.684, 1.86, None),  # 5
        (0.0, 4.61, None),
        (-9.114, 0.8, 1.75211),
        (160.635, 5.01, 1.72916),
        (-10.437, 0.13, None),
        (24.999, 2.8, 1.53071),  # 10
        (-25.191, d11, None),
        (44.007, 1.0, 1.5927),
        (28.619, d13, None),
        (0.0, 4.05, 1.51633),
        (0.0, 1.99, None),  # 15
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

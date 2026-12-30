"""Zoom lens, 16 elements, 18.5 to 137.2 mm, f/3.45 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d15, d17, d20, d23, d28
    1: (5.36232, 1.5, 21.129, 5.97, 3.062, 2.5, 11.23, 38.024897),
    2: (13.6647, 29.46, 6.175, 3.536, 5.497, 6.941, 6.789, 67.563542),
    3: (23.2937, 43.956, 3.0, 2.0, 7.033, 8.73, 5.0, 74.633779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.5648, 8.42661e-06, -5.67193e-08, 2.35593e-10, -4.71958e-13),
    16: (-1.6804, -2.20261e-05, 1.26254e-08, -2.16161e-10, 0.0),
    21: (0.4368, 7.94766e-06, 4.75605e-09, 1.24853e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d15, d17, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (164.7224, 2.0, 1.84666),  # 1
        (69.261, 9.569, 1.49782),
        (-215.6328, 0.1, None),
        (59.9128, 5.133, 1.7725),
        (210.3577, d5, None),  # 5
        (151.4197, 0.15, 1.55389),
        (141.4818, 1.2, 1.7725),
        (13.4456, 5.852, None),
        (-46.954, 1.0, 1.816),
        (50.1225, 0.5, None),  # 10
        (27.2349, 5.33, 1.84666),
        (-29.7129, 0.313, None),
        (-26.7614, 1.0, 1.883),
        (69.142, d14, None),
        (0.0, d15, None),  # 15
        (28.2763, 4.5, 1.49782),
        (-63.7625, d17, None),
        (41.6479, 1.0, 1.84666),
        (25.3852, 6.3, 1.48749),
        (-26.7, d20, None),  # 20
        (-67.5835, 1.4, 1.7725),
        (18.4411, 2.6, 1.85026),
        (30.5414, d23, None),
        (126.3398, 3.816, 1.54282),
        (-47.7988, 0.1, None),  # 25
        (42.8945, 7.746, 1.48749),
        (-20.5949, 1.3, 1.90265),
        (-57.7623, d28, None),  # 28
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=39.03)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

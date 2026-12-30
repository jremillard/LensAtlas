"""Zoom lens, 5 elements, 3.366 to 9.222 mm, f/4.22 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (0.797441, 4.405, 0.504, 0.308),
    2: (1.09152, 1.723, 0.737, 2.74),
    3: (1.29887, 0.594, 1.202, 3.396),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00259195, -8.94631e-05, -3.24372e-06, 3.79659e-07),
    2: (0.0, 0.00297022, 0.000287666, 4.038e-05, -2.37724e-05),
    3: (0.0, -0.0001953, 0.00102292, -0.00024924, 0.000185337),
    4: (0.0, 0.0120109, 0.000833971, 0.000594627, 0.000218635),
    6: (0.0, -0.030192, -0.0218034, 0.00521537, -0.0178632),
    7: (0.0, -0.0379732, -0.00792555, -0.000394979, -0.00263545),
    8: (0.0, -0.0132718, 0.0187234, 0.00922477, -0.00403894),
    9: (0.0, -0.00163399, 0.0123796, -0.00220081, 5.96643e-05),
    10: (0.0, -0.0053758, 0.000430194, -1.21108e-05, 1.28388e-07),
    11: (0.0, -0.0028154, 3.47505e-05, 8.45659e-06, -4.49837e-07),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (12.6174, 0.7, 1.7545),  # 1
        (2.2996, d2, None),
        (2.1497, 1.2848, 1.64015),
        (21.027, 0.4424, None),
        (0.0, 0.3952, None),  # 5
        (7.1112, 1.1498, 1.57859),
        (-2.776, d7, None),
        (-1.6781, 0.6, 1.99442),
        (-10.2655, 1.5132, None),
        (23.3814, 1.5224, 2.0017),  # 10
        (-11.3, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=48.423)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Zoom lens, 6 elements, 4.701 to 13.399 mm, f/3.38 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # entrance pupil diameter, d3, d8, d10, d12
    1: (1.38991, 5.85008, 1.26083, 1.89171, 0.30013),
    2: (2.08956, 3.45351, 2.8908, 0.94414, 2.01345),
    3: (2.59265, 0.39989, 3.77807, 0.61473, 4.50995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0351, 0.003718, -0.00024145, 7.3163e-06, 0.0),
    2: (0.4494, 0.0095068, -0.0013013, 6.5587e-05, 0.0),
    3: (26.6308, 0.0035642, -0.0004596, 1.5817e-05, 0.0),
    4: (-0.1182, 0.0026554, 0.00063836, 2.2038e-06, 4.595e-05),
    5: (-1157000000.0, 0.010894, -0.0009981, 0.0, 0.0),
    7: (52.7438, -0.0028654, -0.0056948, 0.001574, -0.00066403),
    8: (0.3832, -0.0029564, -0.0028904, 0.00055043, 0.0),
    9: (-2421000000.0, -0.0078144, -0.0015147, 0.00010785, 0.0),
    10: (-3.3051, -0.010433, 0.00073724, 1.2763e-05, 0.0),
    11: (-0.0125, 0.017258, 0.00094367, 5.8476e-05, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-10.9672, 0.64, 1.54454),  # 1
        (12.4773, 0.3865, 1.63387),
        (18.4967, d3, None),
        (2.7778, 1.3154, 1.54454),
        (-23310.0, 0.2, None),  # 5
        (0.0, 0.25, None),
        (16.3389, 0.9726, 1.6298),
        (4.7537, d8, None),
        (-212100.0, 1.6834, 1.54454),
        (-2.9018, d10, None),  # 10
        (-2.7194, 0.45, 1.53071),
        (-1111.9523, d12, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.3995, None),  # 14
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
lens = build(table, epd=epd, angle=34.72)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
print(json.dumps(out))

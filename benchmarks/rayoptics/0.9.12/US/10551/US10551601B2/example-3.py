"""Zoom lens, 10 elements, 1 to 3.37 mm, f/2.89 to 5.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d6, d16, d18, d20
    1: (0.346021, 1.90947, 0.07479, 0.27637, 1.11507),
    2: (0.428571, 1.03034, 0.13747, 0.40612, 1.43886),
    3: (0.574106, 0.04886, 0.49243, 0.33772, 2.70424),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.1855, 0.0062428, 0.0217041, 0.0),
    7: (0.0, -0.115156, -0.0671093, -0.133516),
    8: (0.0, 0.00443207, 0.0, 0.0),
    19: (0.0, -0.0242479, 0.0200563, 0.0942333),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (3.0676, 0.0736, 1.8061),  # 1
        (0.866, 0.5399, None),
        (-3.5156, 0.0614, 1.72916),
        (7.1326, 0.0123, None),
        (2.0247, 0.1902, 1.80809),  # 5
        (13.135, d6, None),
        (0.9075, 0.2209, 1.59201),
        (-9.6052, 0.1411, None),
        (0.0, 0.0123, None),
        (0.9301, 0.1902, 1.62299),  # 10
        (-4.1799, 0.0491, 1.801),
        (0.644, 0.0982, None),
        (4.9082, 0.0859, 1.58913),
        (-4.9775, 0.0307, None),
        (3.0676, 0.092, 1.58913),  # 15
        (-10.3052, d16, None),
        (-6.1353, 0.0491, 1.58913),
        (3.4411, d18, None),
        (2.4541, 0.1104, 1.62263),
        (5.4478, d20, None),  # 20
        (0.0, 0.043, 1.5168),
        (0.0, 0.092, None),
        (0.0, 0.043, 1.5168),
        (0.0, 0.0307, None),  # 24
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
lens = build(table, epd=epd, angle=44.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))

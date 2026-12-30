"""Zoom lens, 11 elements, 18.503 to 53.5 mm, f/3.62 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d21
    1: (4.62555, 1.0, 17.878, 4.739, 18.518576),
    2: (8.73818, 9.986, 6.525, 4.739, 30.304109),
    3: (13.3748, 25.233, 2.5, 4.739, 37.340467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.68932e-06, 3.45601e-09, 3.25066e-11, -1.38349e-13),
}  # fmt: skip


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (73.1346, 1.6, 1.84666),  # 1
        (47.7461, 4.468, 1.6968),
        (-2795.9453, d3, None),
        (86.1349, 1.3, 1.804),
        (11.7958, 6.0, None),  # 5
        (-86.9238, 1.0, 1.804),
        (38.6168, 0.1, None),
        (20.8772, 3.0, 1.84666),
        (111.9344, d9, None),
        (32.7034, 2.2, 1.6779),  # 10
        (-64.0118, d11, None),
        (0.0, 0.5, None),
        (9.719, 3.1, 1.58913),
        (-45.7099, 1.1044, 1.95),
        (14.5899, 5.0, None),  # 15
        (30.0, 1.5, 1.90366),
        (200.0, 3.0, None),
        (296.9316, 2.1, 1.71999),
        (-22.1475, 1.6841, None),
        (-9.9417, 1.1, 1.804),  # 20
        (-24.7454, d21, None),  # 21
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
lens = build(table, epd=epd, angle=39.3)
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

"""Zoom lens, 18 elements, 18.576 to 291.016 mm, f/3.58 to 6.36. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d24, d31
    1: (5.18201, 2.1208, 23.6913, 10.0165, 38.023282),
    2: (21.389, 50.6723, 7.8073, 3.1101, 85.338267),
    3: (45.776, 62.6701, 1.8, 2.9, 92.608069),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.236e-06, 2.6807e-08, -2.8568e-10, 8.9611e-13),
    21: (0.0, 8.3968e-06, 4.9005e-09, 0.0, 0.0),
    25: (0.0, -1.0594e-05, 2.6037e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (107.0206, 1.8, 1.903658),  # 1
        (61.2968, 9.0132, 1.4565),
        (-505.7797, 0.1, None),
        (56.5708, 6.566, 1.603001),
        (263.1448, d5, None),  # 5
        (107.6633, 0.15, 1.55389),
        (79.4357, 1.2, 1.816),
        (12.5498, 5.8961, None),
        (-28.1361, 1.0, 1.816),
        (76.8103, 0.1, None),  # 10
        (29.033, 5.0805, 1.84666),
        (-28.2941, 0.7021, None),
        (-20.3234, 1.0, 1.788001),
        (328.3222, d14, None),
        (0.0, 0.5, None),  # 15
        (38.5144, 4.3804, 1.52751),
        (-31.0868, 0.1, None),
        (24.8278, 5.7092, 1.497),
        (-22.4849, 1.0, 1.85026),
        (-1199.4167, 3.0, None),  # 20
        (-52.5575, 0.1, 1.55389),
        (-56.7769, 1.0, 1.772499),
        (32.9354, 1.9482, 1.805181),
        (83.4259, d24, None),
        (38.1701, 5.1517, 1.6779),  # 25
        (-30.3075, 0.1, None),
        (119.1216, 5.7937, 1.51179),
        (-16.9262, 1.0, 1.87878),
        (40.2625, 0.7994, None),
        (88.7687, 4.0188, 1.49797),  # 30
        (-31.8725, d31, None),  # 31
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
lens = build(table, epd=epd, angle=38.753)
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

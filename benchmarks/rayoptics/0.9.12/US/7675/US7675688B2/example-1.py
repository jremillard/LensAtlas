"""Zoom lens, 9 elements, 4.33 to 17.19 mm, f/2.62 to 6.24. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d15, d21
    1: (0.432996, 13.5732, 4.1073, 0.524052),
    2: (0.859994, 4.8967, 9.1468, 0.523942),
    3: (1.719, 0.5, 19.2847, 0.523845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8634, 0.00041557, 8.7782e-06, -7.9464e-08, 3.9377e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (20.7601, 1.0, 1.864),  # 1
        (4.7303, 4.05, None),
        (-42.403, 0.7, 1.603),
        (31.0, 0.1, None),
        (13.1113, 1.65, 1.84666),  # 5
        (83.9806, d6, None),
        (6.1158, 1.5, 1.80139),
        (314.7297, 0.6, None),
        (0.0, -0.5, None),
        (5.3018, 1.8, 1.713),  # 10
        (-129.8364, 0.4, 2.0033),
        (3.6195, 0.45, None),
        (7.5387, 0.4, 1.883),
        (3.4988, 1.65, 1.51823),
        (-25.0532, d15, None),  # 15
        (19.3224, 1.65, 1.603),
        (-29.0728, 1.3736, None),
        (0.0, 0.25, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
lens = build(table, epd=epd, angle=43.24)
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

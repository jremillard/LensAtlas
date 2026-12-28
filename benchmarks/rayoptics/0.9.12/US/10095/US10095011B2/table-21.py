"""US10095011B2/table-21: zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d33
    1: (16.48, 2.9, 42.0, 2.796, 21.573, 7.37, 37.497403),
    2: (28.36, 2.9, 26.8, 16.28, 8.568, 3.035, 51.655427),
    3: (48.5, 2.9, 16.3, 31.927, 1.1, 1.0, 68.114684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.7e-05, -3.432e-08, 1.658e-10, -4.525e-13, 6.761e-16),
    19: (0.0, -2.771e-06, -1.861e-09, -4.742e-12, 3.439e-14, 0.0),
    28: (0.0, 2.556e-05, 5.477e-09, 2.109e-11, -6.647e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (309.418, 1.5, (1.84666, 23.8)),  # 1
        (116.562, 4.919, (1.7725, 49.6)),
        (399.631, 0.15, None),
        (58.904, 5.44, (1.7725, 49.6)),
        (141.429, d5, None),  # 5
        (76.59, 0.3, (1.52972, 42.7)),
        (52.848, 1.2, (1.883, 40.8)),
        (15.738, 10.555, None),
        (-41.158, 1.0, (1.883, 40.8)),
        (54.083, 0.647, None),  # 10
        (39.975, 5.107, (1.59551, 39.2)),
        (-29.412, 1.698, None),
        (-19.368, 1.0, (1.72916, 54.7)),
        (112.517, 3.324, (1.84666, 23.8)),
        (-45.494, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (51.429, 1.2, (1.84666, 23.8)),
        (41.143, 4.467, (1.83481, 42.7)),
        (-67.028, 0.2, None),
        (38.776, 4.342, (1.497, 81.6)),  # 20
        (-837.668, 2.285, None),
        (-35.794, 1.637, (1.883, 40.8)),
        (112.389, d23, None),
        (38.802, 7.951, (1.497, 81.6)),
        (-41.732, 1.0, None),  # 25
        (-1416.037, 2.0, (1.84666, 23.8)),
        (80.556, 0.5, (1.52972, 42.7)),
        (412.606, 2.137, None),
        (-64.326, 1.0, (1.90366, 31.3)),
        (80.112, 5.9, (1.497, 81.6)),  # 30
        (-36.795, 1.0, None),
        (-267.159, 5.727, (1.744, 44.8)),
        (-40.714, d33, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

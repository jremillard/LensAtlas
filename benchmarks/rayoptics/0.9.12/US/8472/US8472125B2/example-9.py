"""Zoom lens, 6 elements, 3.288 to 8.966 mm, f/2.88 to 5.06. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d7, d13
    1: (1.14167, 4.921, 0.457, 0.152),
    2: (1.51169, 1.971, 0.751, 2.783),
    3: (1.77229, 0.673, 1.387, 3.434),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0047457, -0.000190865, -4.99066e-06, 3.62306e-07),
    2: (0.0, 0.00480252, -0.000131168, 0.000244871, -4.94571e-05),
    3: (0.0, -0.00343021, 0.000181093, -5.2713e-05, -1.36913e-05),
    4: (0.0, 0.00193611, 0.000212138, -0.00027016, 2.923e-05),
    6: (0.0, -0.0128537, -0.014509, 0.00962833, -0.00573414),
    7: (0.0, -0.01, -0.00482247, 0.00148349, -0.000713851),
    12: (0.0, -0.00443387, 5.52296e-05, -1.0967e-05, -1.12433e-06),
    13: (0.0, -0.00187455, -0.0001267, 9.86027e-06, -1.04734e-06),
}  # fmt: skip


def rows(d2, d7, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (39.692, 0.7, 1.74329),  # 1
        (2.6464, d2, None),
        (2.9569, 1.8157, 1.58912),
        (-11.1753, 0.8411, None),
        (0.0, 0.479, None),  # 5
        (25.3599, 1.4623, 1.59201),
        (-2.73, d7, None),
        (-2.467, 0.6, 2.0017),
        (-5.6445, 0.8505, None),
        (-2.7456, 0.6, 2.0017),  # 10
        (-5.0974, 0.5894, None),
        (9.422, 1.7149, 1.81467),
        (-32.859, d13, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
lens = build(table, epd=epd, angle=48.841)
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

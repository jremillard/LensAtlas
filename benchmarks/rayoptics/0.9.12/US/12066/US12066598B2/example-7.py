"""Camera lens, 12 elements, 20.51 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 11.0865

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, 2.43759e-05, -2.41897e-08, 1.11961e-09, -1.07335e-11, 3.35241e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.207, 1.57, 1.48749),  # 1
    (17.164, 7.36, None),
    (68.945, 1.5, 1.48749),
    (21.981, 14.04, None),
    (28.19, 6.15, 1.90043),  # 5
    (-24.474, 1.0, 1.8),
    (-425.753, 6.35, None),
    (0.0, 1.85, None),
    (81.838, 1.37, 1.7725),
    (-2397.97, 3.06, None),  # 10
    (-20.494, 1.0, 1.85478),
    (32.211, 2.71, 1.497),
    (-77.068, 0.33, None),
    (153.315, 3.46, 1.58313),
    (-44.555, 0.78, None),  # 15
    (116.756, 4.56, 1.8515),
    (-32.391, 1.5, None),
    (-73.624, 1.74, 1.83481),
    (-45.53, 10.5, None),
    (-23.824, 1.57, 1.57501),  # 20
    (-58.211, 1.57, 1.72916),
    (-45.493, 11.0, None),  # 22
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=46.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

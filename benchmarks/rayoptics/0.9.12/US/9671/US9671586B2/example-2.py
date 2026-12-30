"""Camera lens, 7 elements, 1 mm, f/2.07. RayOptics 0.9.12.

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
EPD = 0.483092

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3144, 0.0491075, 0.000493583, 1.1287),
    11: (-2.1035, 0.0872058, 0.393067, 0.822753),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.92781, 0.03505, 1.5891),  # 1
    (0.51359, 0.55021, None),
    (0.89544, 0.21469, 1.816),
    (-1.10698, 0.05915, 1.5814),
    (3.28604, 0.16649, None),  # 5
    (0.0, 0.30689, None),
    (-0.5813, 0.05039, 1.8052),
    (6.6419, 0.14459, 1.816),
    (-0.85816, 0.00438, None),
    (-4.65103, 0.09639, 1.7725),  # 10
    (-1.11529, 0.43967, None),
    (3.50511, 0.08763, 1.755),
    (-68.4765, 0.67088, None),
    (0.0, 0.06966, 1.5168),
    (0.0, 0.04381, None),  # 15
    (0.0, 0.03067, 1.5168),
    (0.0, 0.03067, None),  # 17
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
lens = build(ROWS, angle=32.97)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Camera lens, 8 elements, 1 mm, f/2.08. RayOptics 0.9.12.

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
EPD = 0.480769

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-14.767, -0.358049, 1.89486, -1.616),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.44963, 0.04352, 1.5168),  # 1
    (0.58892, 0.56579, None),
    (1.15776, 0.13057, 1.816),
    (-23.9371, 0.0087, None),
    (1.1112, 0.17409, 1.816),  # 5
    (-0.98386, 0.04352, 1.6034),
    (0.72683, 0.15233, None),
    (0.0, 0.21326, None),
    (-0.45306, 0.04352, 1.7283),
    (-8.79337, 0.15233, 1.713),  # 10
    (-0.58572, 0.0087, None),
    (-10.9935, 0.08705, 1.6935),
    (-1.42342, 0.37924, None),
    (2.61136, 0.12186, 1.5168),
    (-7.82505, 0.43221, None),  # 15
    (0.0, 0.0692, 1.5168),
    (0.0, 0.04352, None),
    (0.0, 0.03047, 1.5168),
    (0.0, 0.09749, None),  # 19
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
lens = build(ROWS, angle=32.78)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

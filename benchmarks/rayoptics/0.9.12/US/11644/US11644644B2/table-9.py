"""Miniature camera lens, 3 elements, 1.897 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.774286

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (8.4921, -0.7041, 18.404, -332.56, 3278.6, -19308.0, 69539.0, -150280.0, 179100.0, -90599.0),
    3: (93.341, -0.66947, 28.361, -601.66, 8106.9, -70804.0, 410040.0, -1506800.0, 2989800.0, -1759400.0),
    5: (1.8734, -0.58085, 3.579, -66.29, 559.56, -2914.1, 9510.6, -17808.0, 16726.0, -5539.5),
    6: (-0.96775, 0.29722, -9.9659, 103.71, -658.17, 2623.2, -6587.4, 10017.0, -8343.0, 2910.7),
    7: (-41.116, -1.1442, 1.4215, -1.0577, 0.75537, -0.7598, 0.76406, -0.47855, 0.15422, -0.019717),
    8: (-4.8549, -0.67796, 1.0556, -1.3505, 1.3444, -1.0084, 0.53154, -0.1815, 0.035776, -0.0030859),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.557, None),  # 1
    (2.167, 0.529, 1.5444),
    (-4.021, 0.028, None),
    (0.0, 0.506, None),  # 4: stop
    (-1.886, 0.606, 1.5444),  # 5
    (-0.664, 0.242, None),
    (1.874, 0.276, 1.64),
    (0.632, 0.328, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.162, None),  # 10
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
lens = build(ROWS, angle=42.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

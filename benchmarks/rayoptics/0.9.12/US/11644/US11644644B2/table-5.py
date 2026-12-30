"""Miniature camera lens, 3 elements, 1.788 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 0.729796

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (9.4709, -0.76398, 19.2, -335.52, 3285.0, -19301.0, 69522.0, -150390.0, 179300.0, -90506.0),
    3: (104.54, -1.0618, 31.596, -616.22, 8053.2, -70927.0, 411190.0, -1490300.0, 3038100.0, -2645000.0),
    5: (-2.5891, -0.22837, 2.65, -62.196, 558.68, -2935.0, 9420.6, -17658.0, 17635.0, -7228.8),
    6: (-2.3986, 0.083305, -10.635, 105.18, -657.44, 2621.6, -6591.0, 10018.0, -8328.9, 2895.5),
    7: (-1.7966, -1.0893, 1.3726, -1.0815, 0.75051, -0.76432, 0.77307, -0.47805, 0.1534, -0.019805),
    8: (-2.8566, -0.66552, 1.0697, -1.3531, 1.3425, -1.0086, 0.53208, -0.1811, 0.035447, -0.0030329),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.368, None),  # 1
    (2.708, 0.317, 1.5444),
    (-6.617, 0.051, None),
    (0.0, 0.573, None),  # 4: stop
    (-1.35, 0.524, 1.5444),  # 5
    (-0.567, 0.053, None),
    (0.772, 0.243, 1.64),
    (0.446, 0.619, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.238, None),  # 10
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
lens = build(ROWS, angle=44.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Camera lens, 6 elements, 16.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.10132

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.2528, -1.9487e-05, -2.6375e-07, -2.4481e-09, -3.1091e-11, -5.3115e-14),
    2: (0.1072, 1.2436e-05, 1.3728e-07, -4.3608e-09, -1.3093e-10, 0.0),
    7: (-1.7194, -4.8597e-05, -1.2513e-07, -5.9151e-09, 1.3829e-10, -9.0245e-13),
    8: (4.479, 4.5741e-07, -6.9083e-08, -1.5e-09, 8.2123e-11, -5.6514e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.4959, 4.986, 1.81),  # 1
    (13.3889, 2.8819, None),
    (0.0, 3.3938, None),
    (-23.8787, 0.9, 1.85),
    (42.0103, 4.7316, 1.62),  # 5
    (-13.5653, 0.15, None),
    (23.1403, 4.0529, 1.59),
    (-21.6504, 0.15, None),
    (9.0342, 3.7397, 1.5),
    (28.6906, 2.2803, 1.64),  # 10
    (5.9845, 3.5, None),
    (0.0, 0.95, 1.52),
    (0.0, 3.4969, None),  # 13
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
lens = build(ROWS, angle=15.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

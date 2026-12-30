"""Camera lens, 6 elements, 16.31 mm. RayOptics 0.9.12.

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
EPD = 4.05036

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.8739, -4.321e-05, -9.0268e-07, -3.8833e-09, -1.1919e-10, 7.538e-13),
    2: (-1.3323, -0.0001046, -1.4299e-06, -8.5481e-09, -3.3189e-10, 5.3462e-12),
    7: (-0.6865, -5.8408e-05, -1.0418e-07, 1.9624e-09, -1.9554e-11, 5.3093e-14),
    8: (1.4328, 1.1649e-05, -2.1344e-08, 2.4572e-09, -1.8437e-11, 7.5619e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.4843, 3.812, 1.81),  # 1
    (10.0405, 3.39, None),
    (0.0, 1.698, None),
    (-36.0351, 0.95, 1.85),
    (24.775, 5.09, 1.62),  # 5
    (-17.7366, 0.15, None),
    (25.8358, 5.62, 1.59),
    (-15.3185, 0.15, None),
    (9.1487, 5.16, 1.5),
    (47.8223, 0.95, 1.63),  # 10
    (6.02, 3.5, None),
    (0.0, 0.95, 1.52),
    (0.0, 4.1, None),  # 13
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

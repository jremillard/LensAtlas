"""Endoscope objective, 7 elements, 1 mm, f/3.94. RayOptics 0.9.12.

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
EPD = 0.253807

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.02725, 0.0038296, -0.0074369),
    17: (0.0, 0.025928, 0.0032364, -8.3863e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.185, 0.3268, 1.883),  # 1
    (0.564, 0.2418, None),
    (3.1632, 0.3464, 1.84666),
    (-1.2492, 0.0654, None),
    (0.0, 0.0654, None),  # 5
    (-1.1727, 0.1961, 1.80518),
    (1.9701, 0.6863, 1.51633),
    (-0.8505, 0.0654, None),
    (6.8599, 0.1669, 1.84666),
    (1.9087, 0.8824, 1.51633),  # 10
    (-1.6859, 0.1373, None),
    (0.0, 0.2614, 1.51633),
    (0.0, 0.4575, 1.52),
    (0.0, 0.2614, 1.51633),
    (0.0, 0.2553, None),  # 15
    (2.368, 0.7516, 1.51633),
    (-23.8332, 0.3154, None),
    (0.0, 1.2222, 1.54869),
    (0.0, 0.2614, 1.51633),
    (0.0, -0.143185, None),  # 20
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
lens = build(ROWS, angle=59.718)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

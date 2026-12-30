"""Wide-angle lens, 4 elements, 1.028 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.467273

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.3632, 2.1631, -5.8074, 40.311, -164.75, 640.18, -1005.9, 580.45, 2340.9, 6464.1),
    3: (3.5889, 3.8727, -42.551, 1246.6, -24601.0, 305500.0, -2093800.0, 6652300.0, 4376200.0, -69402000.0),
    5: (200.0, -0.20944, 24.306, -238.08, -638.85, -6999.1, 343940.0, 4542300.0, 12099000.0, -1105600000.0),
    6: (-45.637, -3.3813, 12.2, -42.18, 98.839, -131.25, 71.796, 7.2419, 5.5914, 12.036),
    7: (-6.4884, -0.072053, -0.76077, 3.4132, -10.891, 20.747, -19.491, 6.578, 0.20895, -0.0060878),
    8: (-1.3311, 1.4559, -4.2723, 11.058, -27.9, 46.68, -40.854, 14.413, -0.11864, -0.20229),
    9: (-2.0544, -1.1405, 10.351, -35.011, 65.333, -72.233, 43.952, -11.202, 0.01904, 0.034971),
    10: (-3.2669, -1.2455, 6.8536, -12.908, 12.589, -6.8701, 1.9614, -0.2087, 0.0021115, -0.0050077),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.384, None),  # 1
    (1.38, 0.185, 1.6153),
    (0.722, 0.199, None),
    (0.0, 0.013, None),  # 4: stop
    (7.819, 0.891, 1.5444),  # 5
    (0.784, 0.055, None),
    (0.406, 0.898, 1.5444),
    (-0.552, 0.163, None),
    (-0.32, 0.264, 1.67),
    (-0.491, 0.191, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.37, None),  # 12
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
lens = build(ROWS, angle=51.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

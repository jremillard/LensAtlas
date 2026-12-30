"""Wide-angle lens, 6 elements, 2.611 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.08792

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-28.771, -0.012176, 0.4077, -5.5724, 48.006, -256.89, 866.18, -1782.0, 2049.1, -1007.6),
    3: (8.3646, 0.011629, -0.58036, 13.675, -167.91, 1292.7, -6213.1, 18288.0, -30122.0, 21474.0),
    5: (-99.0, -0.15139, -0.33579, 2.6983, -16.534, -13.352, 745.71, -3995.2, 9162.5, -7797.4),
    6: (0.19937, 0.24999, -4.3194, 28.71, -146.04, 535.95, -1370.5, 2325.5, -2371.2, 1120.7),
    7: (-98.983, 0.22093, -3.6324, 21.37, -91.463, 271.1, -533.5, 660.31, -464.17, 141.98),
    8: (-63.606, 0.39814, -2.3379, 9.2025, -27.818, 59.705, -86.533, 79.882, -42.064, 9.5456),
    9: (3.8094, -0.3063, 0.85633, -3.9154, 11.924, -22.654, 25.642, -15.553, 4.008, -0.12302),
    10: (-99.0, -0.33812, 1.2134, -4.3005, 9.9938, -15.762, 16.483, -11.0, 4.2372, -0.71058),
    11: (-0.77929, -0.43583, 1.5465, -2.7224, 2.0439, 0.86377, -3.1157, 2.6514, -1.0374, 0.16068),
    12: (-3.3121, -0.41326, 0.74781, -1.1958, 1.5808, -1.8951, 1.8015, -1.0684, 0.33547, -0.042415),
    13: (0.17791, 0.061176, -0.16316, -0.013653, 0.15016, -0.13152, 0.05755, -0.014198, 0.0018823, -0.00010446),
    14: (-4.9686, 0.098714, -0.20876, 0.16436, -0.076168, 0.022286, -0.0041603, 0.00048009, -3.1194e-05, 8.729e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.276, None),  # 1
    (5.894, 0.216, 1.6701),
    (16.869, 0.06, None),
    (0.0, 0.043, None),  # 4: stop
    (-16.624, 0.382, 1.5661),  # 5
    (-1.534, 0.038, None),
    (-9385.112, 0.2, 1.6701),
    (2.426, 0.195, None),
    (9.15, 0.458, 1.5444),
    (9.083, 0.393, None),  # 10
    (-2.476, 0.63, 1.5346),
    (-0.655, 0.03, None),
    (2.235, 0.474, 1.6701),
    (0.757, 0.7, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.503, None),  # 16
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
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

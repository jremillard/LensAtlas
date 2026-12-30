"""Miniature camera lens, 4 elements, 2.795 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.970486
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.65717, 0.003828, 3.7836, -27.872, 90.731, 5.7728, -445.66, -850.72, 6447.4, -8016.3),
    4: (6.193, 0.32777, -2.2506, 27.026, -122.23, 363.61, -341.53, 36.496, -1.5282, -213.54),
    5: (-6.2923, -0.61202, -0.49616, -4.3802, 86.579, -603.56, 1529.7, -1340.1, 81.939, -172.11),
    8: (9.0315, -0.069099, 0.21782, -0.52328, 0.56027, -0.33684, 0.116, -0.021794, 0.0019364, -5.5582e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.764, 0.339, 1.51),  # 1
    (0.0, 0.3, 1.52),
    (0.0, 0.05, 1.57),
    (2.066, 0.354, None),
    (-2.349, 0.063, 1.51),  # 5
    (0.0, 1.038, 1.52),
    (0.0, 0.419, 1.57),
    (40.295, 0.051, None),
    (0.0, 0.12, None),
    (0.0, 0.4, 1.4714),  # 10
    (0.0, 0.046, None),  # 11
]


def build(table, epd=EPD, angle=0.0, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_b1"] = focal_length(build(ROWS[0:4], first=1))
out["f_b2"] = focal_length(build(ROWS[4:8], first=5))
lens = build(ROWS, angle=31.001)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

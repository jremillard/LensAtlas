"""Wide-angle lens, 7 elements, 4.305 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.11029

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    4: (-1.1731, -0.010015, -0.00091127, 0.0014537, -0.0011263, 0.00053196, -0.00015055, 2.378e-05, -1.7757e-06, 3.7314e-08, 0.0),
    5: (0.78331, -0.0061139, -0.00083667, 0.0018657, -0.0014834, 0.00071218, -0.00020774, 3.5556e-05, -3.2405e-06, 1.1954e-07, 0.0),
    15: (295.72, -0.0085815, 0.00042307, -0.00042805, 0.00015973, -3.5852e-05, 4.7089e-06, -3.4922e-07, 1.3588e-08, -2.0815e-10, 0.0),
    16: (7.5303, -0.0051172, 0.00022229, -0.00017534, 7.3433e-05, -1.7955e-05, 2.7517e-06, -2.6737e-07, 1.5989e-08, -5.3614e-10, 7.7115e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.408, None),  # 1
    (40.0, 0.7, 1.5891),
    (2.718, 1.971, None),
    (-8.012, 1.003, 1.81),
    (-55.631, 0.734, None),  # 5
    (0.0, -0.1, None),  # 6: stop
    (10.737, 1.517, 1.7725),
    (-8.392, 0.48, None),
    (28.93, 1.45, 1.5891),
    (-9.045, 0.08, None),  # 10
    (6.796, 2.806, 1.5928),
    (-3.639, 0.0, None),
    (-3.639, 0.5, 1.7847),
    (29.397, 1.486, None),
    (-181.63, 2.373, 1.5891),  # 15
    (-18.596, 0.055, None),
    (0.0, 0.7, 1.5168),
    (0.0, 2.245, None),  # 18
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=69.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

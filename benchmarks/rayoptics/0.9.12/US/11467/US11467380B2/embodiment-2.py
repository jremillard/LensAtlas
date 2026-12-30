"""Wide-angle lens, 5 elements, 1.429 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 0.643694

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.231, 1.1193, -2.9069, 7.5084, -16.023, 25.326, -28.007, 20.141, -8.3622, 1.5056),
    3: (8.7896, 1.4187, 2.8361, -89.15, 903.74, -5196.1, 18327.0, -39241.0, 46893.0, -24133.0),
    5: (-4.5133, 0.81791, -47.101, 1342.5, -23296.0, 249290.0, -1654000.0, 6581300.0, -14280000.0, 12835000.0),
    6: (-2.8166, 0.57189, -42.2, 715.14, -7504.9, 51328.0, -229300.0, 643370.0, -1026900.0, 709510.0),
    7: (8.9118, 0.58506, -40.32, 584.54, -5304.9, 31530.0, -122620.0, 299560.0, -415960.0, 249500.0),
    8: (-2.1103, 0.6328, -20.264, 197.59, -1174.9, 4460.4, -10805.0, 16123.0, -13501.0, 4857.6),
    9: (1.7179, 0.86657, -3.0781, -2.4065, 69.553, -294.64, 650.2, -833.62, 596.52, -185.54),
    10: (-1.7946, 0.66549, -5.438, 22.209, -77.056, 210.33, -381.87, 416.29, -244.8, 60.327),
    11: (-6.5149, -0.039922, -5.4219, 22.314, -62.283, 128.17, -178.0, 150.35, -68.528, 12.892),
    12: (-2.3445, -1.0223, 1.4532, -1.5162, 1.1125, -0.42989, -0.098172, 0.19361, -0.080542, 0.011647),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.809, None),  # 1
    (-2.901, 0.272, 1.545),
    (2.991, 0.537, None),
    (0.0, -0.004, None),  # 4: stop
    (2.489, 0.651, 1.545),  # 5
    (-0.844, 0.054, None),
    (2.46, 0.224, 1.661),
    (1.309, 0.232, None),
    (-1.901, 0.623, 1.545),
    (-0.7, 0.045, None),  # 10
    (1.679, 0.354, 1.661),
    (0.706, 0.407, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.3, None),  # 14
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
lens = build(ROWS, angle=59.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

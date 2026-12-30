"""Wide-angle lens, 7 elements, 4.906 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.4049

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    4: (-1.6311, -0.0022866, -0.017002, 0.015775, -0.0066816, 0.00081778, 0.00036166, -0.00015709, 2.3333e-05, -1.2549e-06, 0.0),
    5: (121.76, -0.0053236, -0.0036771, 0.0067016, -0.0058538, 0.0029835, -0.00091188, 0.00016444, -1.6121e-05, 6.6229e-07, 0.0),
    15: (66.028, -0.00063592, -0.0085887, 0.0054286, -0.0021621, 0.00054055, -8.4622e-05, 8.0058e-06, -4.1679e-07, 9.154e-09, 0.0),
    16: (11.005, -0.0053457, 0.00020403, -0.0001293, 5.232e-05, -1.2281e-05, 1.8139e-06, -1.6992e-07, 9.7276e-09, -3.0881e-10, 4.1537e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -5.373, None),  # 1
    (-55.699, 2.001, 1.5891),
    (2.851, 1.734, None),
    (-8.145, 0.953, 1.81),
    (-55.727, 0.685, None),  # 5
    (0.0, -0.131, None),  # 6: stop
    (10.68, 1.386, 1.7725),
    (-8.445, 0.487, None),
    (21.903, 1.599, 1.5891),
    (-10.083, 0.271, None),  # 10
    (6.785, 2.823, 1.5928),
    (-3.603, 0.0, None),
    (-3.603, 0.691, 1.7847),
    (29.222, 1.515, None),
    (-76.806, 2.936, 1.5891),  # 15
    (-19.73, 0.225, None),
    (0.0, 0.7, 1.5168),
    (0.0, 2.416, None),  # 18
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
lens = build(ROWS, angle=64.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

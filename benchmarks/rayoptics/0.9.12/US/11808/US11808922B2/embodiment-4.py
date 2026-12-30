"""Wide-angle lens, 6 elements, 2.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.02682

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-200.0, 0.50178, -0.61116, 0.61985, -0.33102, -0.16978, 0.26011, -0.07578),
    3: (-0.11395, 0.7348, -0.315, -0.82781, 5.8228, -10.468, 4.5229, 1.6316),
    5: (-21.363, 0.12933, 0.015782, -1.5205, 8.1308, -28.939, 54.219, -43.506),
    6: (-2.6115, -0.15216, -0.6674, 2.6089, -6.2788, 7.4588, -3.6973, -0.026994),
    7: (-200.0, -0.096941, -0.75157, 1.3251, -0.092433, -4.0042, 5.8617, -2.4445),
    8: (-200.0, 0.18818, -0.91264, 1.8511, -2.4085, 1.9624, -0.94432, 0.23345),
    9: (-15.454, -0.33288, 0.90483, -1.5398, 1.7332, -1.2137, 0.47893, -0.082451),
    10: (-58.62, -0.14117, -0.3988, 1.0185, -1.2655, 0.92594, -0.35191, 0.052404),
    11: (3.492, 0.26515, -0.39602, 0.35401, -0.24373, 0.093333, -0.016977, 0.0011434),
    12: (-5.9283, 0.29328, 0.068693, -0.31439, 0.22293, -0.077206, 0.013475, -0.00093418),
    13: (-4.197, -0.1203, -0.0044724, -0.039263, 0.05538, -0.028909, 0.006956, -0.00063491),
    14: (-3.9391, -0.085903, -0.0020386, 0.017769, -0.0087059, 0.001951, -0.00021553, 9.6461e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.748, None),  # 1
    (21.054, 0.222, 1.5444),
    (2.078, 0.526, None),
    (0.0, -0.047, None),  # 4: stop
    (3.02, 0.773, 1.5444),  # 5
    (-1.996, 0.129, None),
    (-225.579, 0.23, 1.661),
    (3.999, 0.168, None),
    (2.921, 0.469, 1.5444),
    (2.874, 0.279, None),  # 10
    (4.908, 0.596, 1.5444),
    (-1.028, 0.155, None),
    (1.507, 0.369, 1.661),
    (0.642, 0.597, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.424, None),  # 16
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
lens = build(ROWS, angle=58.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

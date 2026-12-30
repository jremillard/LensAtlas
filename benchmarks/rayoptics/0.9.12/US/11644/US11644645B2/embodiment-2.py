"""Wide-angle lens, 4 elements, 1.422 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 0.646364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-48.119, 1.0711, -2.8963, 9.3786, -21.92, 29.827, -9.3618, -31.826, 43.983, -17.956),
    3: (9.7071, 1.5499, 18.548, -641.43, 11215.0, -115350.0, 725650.0, -2730400.0, 5643000.0, -4912300.0),
    5: (28.298, 0.23988, -10.528, 296.15, -5002.3, 52172.0, -341160.0, 1355400.0, -2984700.0, 2774700.0),
    6: (27.864, -2.0034, 6.3955, -15.411, 3.0312, 132.51, -482.03, 835.27, -748.76, 282.17),
    7: (-7.2519, -0.35664, 1.4907, -4.972, 11.006, -16.94, 18.976, -15.167, 7.5404, -1.6703),
    8: (-1.243, 0.98594, -4.4503, 11.621, -19.838, 20.879, -11.394, 1.3257, 1.3804, -0.43724),
    9: (-17.001, -0.13612, -4.0459, 13.375, -28.815, 44.466, -44.57, 26.767, -8.6867, 1.1686),
    10: (-2.9385, -0.87056, 1.2393, -1.3197, 0.96162, -0.37044, 0.018284, 0.03888, -0.013016, 0.0013142),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.668, None),  # 1
    (-4.759, 0.32, 1.5444),
    (2.372, 0.348, None),
    (0.0, -0.02, None),  # 4: stop
    (2.64, 1.028, 1.5444),  # 5
    (5.273, 0.069, None),
    (0.852, 1.049, 1.5444),
    (-1.04, 0.03, None),
    (1.594, 0.325, 1.67),
    (0.591, 0.3, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.367, None),  # 12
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
lens = build(ROWS, angle=57.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

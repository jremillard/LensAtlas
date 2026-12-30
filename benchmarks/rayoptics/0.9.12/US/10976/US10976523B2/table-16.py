"""Miniature camera lens, 7 elements, 4.05 mm, f/1.52. RayOptics 0.9.12.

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
EPD = 2.63059

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0788, -0.010537, 0.0068724, -0.024557, 0.018127, -0.0057261, -0.0026661, 0.002374, -0.00062774, 5.9655e-05),
    2: (2.3295, 0.0081196, -0.073777, 0.091975, -0.1887, 0.24311, -0.17096, 0.067207, -0.014035, 0.0012186),
    3: (-86.1242, -0.011904, -0.049548, 0.072705, -0.15501, 0.24975, -0.2179, 0.10417, -0.026056, 0.0026984),
    4: (-24.3875, -0.0097951, -0.082367, 0.21299, -0.49242, 0.83103, -0.86746, 0.53132, -0.1761, 0.024559),
    6: (-1.0115, -0.051276, 0.017244, -0.097372, 0.16591, -0.19872, 0.1385, -0.04374, 0.0035962, 0.00054649),
    7: (19.0546, -0.0051616, -0.068964, 0.18083, -0.54436, 0.87532, -0.84744, 0.50451, -0.16782, 0.023587),
    8: (14.3465, 0.045537, -0.40769, 0.49886, 0.37944, -2.2548, 3.4212, -2.5673, 0.97675, -0.15169),
    9: (34.879, 0.21792, -1.0222, 1.815, -1.9647, 1.2306, -0.29928, -0.078105, 0.057869, -0.0087873),
    10: (4.8332, 0.17827, -0.57499, 0.92229, -1.058, 0.828, -0.425, 0.13656, -0.024893, 0.0019445),
    11: (-98.9134, 0.014987, -0.033383, 0.049612, -0.08325, 0.0718, -0.034734, 0.0099092, -0.001582, 0.0001094),
    12: (-21.339, -0.049439, 0.062581, -0.21653, 0.24613, -0.14973, 0.052764, -0.010383, 0.0010009, -3.1974e-05),
    13: (-10.5306, 0.14036, -0.07981, -0.09166, 0.11465, -0.05174, 0.011311, -0.0010542, -1.7754e-06, 4.6238e-06),
    14: (-0.0419, 0.11383, -0.065186, -0.12238, 0.17185, -0.094079, 0.027797, -0.0046615, 0.00041821, -1.5617e-05),
    15: (-34.3123, 0.068503, -0.16551, 0.12535, -0.052976, 0.013644, -0.0021718, 0.0002068, -1.0667e-05, 2.2506e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9297, 0.6658, 1.55),  # 1
    (4.9043, 0.1, None),
    (7.457, 0.2, 1.67),
    (3.1935, 0.1003, None),
    (0.0, 0.1, None),  # 5
    (2.1124, 0.4439, 1.55),
    (7.2655, 0.5661, None),
    (-4.8884, 0.2259, 1.65),
    (-8.6515, 0.1, None),
    (4.9836, 0.45, 1.55),  # 10
    (3.9044, 0.2053, None),
    (2.9545, 0.5966, 1.65),
    (-6.3039, 0.2701, None),
    (-2.8163, 0.2, 1.54),
    (2.7161, 0.77, None),  # 15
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
lens = build(ROWS, angle=39.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

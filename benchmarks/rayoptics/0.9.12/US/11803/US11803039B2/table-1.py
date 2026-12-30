"""Wide-angle lens, 6 elements, 2.289 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 1.12206

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-39.814, 0.11743, -0.064834, 0.03028, -0.01036, 0.0024688, -0.00038625, 3.6186e-05, -1.6519e-06, 1.7338e-08),
    3: (41.312, 0.27049, -0.21994, 0.21321, -0.17412, 0.10647, -0.044806, 0.011621, -0.0016401, 9.5938e-05),
    4: (-31.182, 0.27131, -0.74177, 1.4133, -2.2806, 2.43, -1.5863, 0.62005, -0.1346, 0.012555),
    5: (-7.099, 0.0074454, -0.13191, 0.41071, -1.5071, 3.237, -4.0642, 3.1038, -1.3502, 0.26034),
    7: (0.0, 0.013491, -0.12484, 1.0775, -6.3854, 22.402, -48.104, 61.246, -42.351, 12.053),
    8: (-7.2712, -0.11364, -0.0096717, 0.15691, -0.89707, 1.9942, -2.2693, 0.86719, 0.49679, -0.43578),
    9: (0.0, -0.27309, 0.24022, -0.77505, 1.8396, -3.0974, 3.3459, -2.1565, 0.71503, -0.082723),
    10: (-58.478, -0.10322, -0.0012651, 0.098207, -0.19615, 0.22628, -0.15815, 0.066772, -0.01573, 0.0016013),
    11: (-90.893, -0.016815, -0.022654, 0.055919, -0.046241, 0.018889, -0.0026288, -0.00082063, 0.0003414, -3.3505e-05),
    12: (-4.0139, -0.088603, 0.015098, 0.044307, -0.061522, 0.045408, -0.018698, 0.0042684, -0.00050817, 2.4727e-05),
    13: (-0.26571, -0.17106, 0.060836, -0.015407, 0.0029149, -0.00038915, 3.3368e-05, -1.6195e-06, 3.3219e-08, 1.5358e-11),
    14: (-4.3576, -0.070786, 0.028004, -0.0081758, 0.0016434, -0.00022331, 1.9833e-05, -1.0893e-06, 3.33e-08, -4.3114e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.953, None),  # 1
    (-3.293, 0.406, 1.5444),
    (15.905, 0.88, None),
    (2.317, 0.285, 1.6153),
    (4.234, 0.382, None),  # 5
    (0.0, 0.057, None),  # 6: stop
    (4.319, 0.577, 1.5267),
    (-3.264, 0.349, None),
    (14.448, 0.268, 1.67),
    (4.122, 0.207, None),  # 10
    (183.512, 1.248, 1.5444),
    (-0.896, 0.05, None),
    (2.902, 0.506, 1.5876),
    (0.757, 0.738, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.378, None),  # 16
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

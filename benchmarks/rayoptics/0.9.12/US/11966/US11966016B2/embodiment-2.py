"""Wide-angle lens, 6 elements, 1.722 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 0.7175

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (34.15, 0.63122, -0.81873, 1.2345, -1.5169, 1.403, -0.9202, 0.28243),
    3: (-4.6591, 0.88241, -0.8014, 2.8162, -10.153, 33.252, -55.649, 31.903),
    5: (-10.076, 0.037202, 0.37248, -13.811, 136.8, -824.43, 2561.4, -3312.7),
    6: (-11.188, -1.4205, 5.0214, -17.872, 36.888, -46.818, 32.895, -18.035),
    7: (20.502, -0.73125, 0.36169, -0.11123, -3.7161, -2.0422, 25.0, -23.168),
    8: (-13.818, 0.11795, -1.8411, 7.7172, -19.692, 29.36, -23.942, 8.6414),
    9: (6.4926, 0.44151, -0.76278, 0.53441, 3.7375, -10.439, 10.64, -3.9838),
    10: (-3.0933, 0.72653, -4.3339, 10.636, -16.23, 15.743, -8.3752, 1.7884),
    11: (89.656, 1.2574, -4.4106, 8.4106, -11.739, 10.903, -5.8067, 1.3071),
    12: (-2.529, 1.4979, -3.6763, 4.7635, -3.8726, 2.0301, -0.66332, 0.10362),
    13: (-1.4628, -0.23656, -1.9985, 4.3379, -4.2589, 2.1616, -0.51649, 0.040372),
    14: (-3.127, -0.54761, 0.60126, -0.41248, 0.179, -0.048055, 0.0071622, -0.00044393),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.839, None),  # 1
    (-6.432, 0.246, 1.5444),
    (4.475, 0.593, None),
    (0.0, 0.0, None),  # 4: stop
    (2.627, 0.664, 1.5444),  # 5
    (-1.078, 0.02, None),
    (3.425, 0.21, 1.64),
    (1.7, 0.223, None),
    (-2.803, 0.553, 1.5444),
    (-1.866, 0.108, None),  # 10
    (-45.641, 0.392, 1.5444),
    (-1.067, 0.096, None),
    (1.984, 0.316, 1.64),
    (0.588, 0.321, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.214, None),  # 16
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

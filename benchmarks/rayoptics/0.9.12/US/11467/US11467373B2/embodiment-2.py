"""Wide-angle lens, 4 elements, 1.217 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 0.593659

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-33.638, 1.2039, -6.5444, 60.213, -512.69, 3288.0, -14030.0, 36601.0, -52397.0, 31430.0),
    3: (-9.5611, 6.9613, -40.468, 1172.6, -29757.0, 460630.0, -4176900.0, 22930000.0, -73203000.0, 109160000.0),
    5: (-943.34, 0.38571, 3.0435, -288.62, 7485.0, -101200.0, 810430.0, -4092400.0, 12853000.0, -19479000.0),
    6: (638.25, -5.0576, 32.222, -227.91, 1244.9, -4739.3, 12024.0, -19961.0, 18672.0, -3974.7),
    7: (-9.583, 0.15268, -1.6595, 14.149, -65.597, 216.29, -493.57, 666.66, -450.69, 107.49),
    8: (-1.3905, 2.6447, -20.448, 113.31, -426.18, 1165.4, -2272.8, 2887.0, -2103.7, 676.45),
    9: (-326.72, 0.35218, -26.369, 214.18, -989.2, 2995.2, -6064.4, 7852.9, -5805.8, 1846.8),
    10: (-0.85224, -4.0071, 15.617, -48.404, 113.54, -198.2, 245.58, -200.06, 94.973, -19.712),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.679, None),  # 1
    (1.816, 0.368, 1.6153),
    (0.558, 0.311, None),
    (0.0, -0.002, None),  # 4: stop
    (5.493, 0.485, 1.5346),  # 5
    (82.84, 0.056, None),
    (0.601, 0.739, 1.5346),
    (-0.62, 0.037, None),
    (3.378, 0.231, 1.67),
    (0.564, 0.33, None),  # 10
    (0.0, 0.61, 1.5168),
    (0.0, 0.19, None),  # 12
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
lens = build(ROWS, angle=52.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

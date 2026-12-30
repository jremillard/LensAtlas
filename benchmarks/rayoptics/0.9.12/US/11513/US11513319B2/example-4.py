"""Wide-angle lens, 7 elements, 4.41 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.45008

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.04426394, -0.02327995, 0.01829555, -0.01011861, 0.003539015, -0.0007346701, 7.868983e-05, -3.206694e-06, 0.0),
    2: (0.0, 0.1187962, -0.1157073, 0.1244525, -0.1006579, 0.05567959, -0.0204341, 0.004704485, -0.0006106044, 3.398842e-05),
    3: (0.0, -0.06004227, -0.00460872, 0.01910371, -0.02824778, 0.01455481, -0.00234379, 0.0, 0.0, 0.0),
    4: (0.0, -0.1706298, 0.186401, -0.2779818, 0.2962251, -0.2034976, 0.07909669, -0.01192825, 0.0, 0.0),
    6: (0.0, -0.008577157, -0.03027017, 0.05650167, -0.1060082, 0.1232576, -0.09055756, 0.03651721, -0.005821089, 0.0),
    7: (1.556592, -0.02397334, -0.05064464, 0.1108672, -0.1577207, 0.1229118, -0.05020709, 0.008394567, 0.0, 0.0),
    8: (0.0, -0.2317078, 0.5525204, -0.8938362, 0.9713274, -0.6635227, 0.2874009, -0.07675993, 0.01151602, -0.0007398392),
    9: (0.0, -0.1570946, 0.239278, -0.3561126, 0.3309687, -0.1823757, 0.0620651, -0.01298446, 0.001548296, -8.13e-05),
    10: (0.0, 0.1965673, -0.2700715, 0.2557666, -0.1852837, 0.09581295, -0.03334549, 0.00735627, -0.0009274818, 5.071105e-05),
    11: (0.0, 0.02949169, 0.08308701, -0.09124832, 0.04367386, -0.01197242, 0.002037687, -0.0002189236, 1.397038e-05, -4.105968e-07),
    12: (-8.734524, -0.02147537, -0.001133301, -0.008785381, 0.007696092, -0.004107572, 0.001292619, -0.0002218048, 1.921759e-05, -6.595976e-07),
    13: (-9.314254, -0.03740352, 0.005995195, -0.003885859, 0.001404605, -0.0003104224, 4.905823e-05, -5.095907e-06, 2.923762e-07, -6.848465e-09),
    14: (0.0, -0.1647134, 0.08920998, -0.02675224, 0.004938097, -0.0005781215, 4.308854e-05, -1.984418e-06, 5.156088e-08, -5.787489e-10),
    15: (0.0, -0.09550239, 0.03772603, -0.008686744, 0.001225552, -0.0001114126, 6.541232e-06, -2.390863e-07, 4.938606e-09, -4.40818e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-15.4139, 0.5123, 1.544),  # 1
    (-4.7303, 0.015, None),
    (2.346, 0.3156, 1.671),
    (1.9483, 0.3086, None),
    (0.0, 0.2626, None),  # 5
    (6.7906, 0.7801, 1.535),
    (-3.2869, 0.6836, None),
    (-1.7972, 0.3645, 1.671),
    (-4.635, 0.015, None),
    (-37.303, 0.6164, 1.544),  # 10
    (-3.9127, 0.2262, None),
    (1.5339, 0.5613, 1.671),
    (1.5538, 0.5432, None),
    (62.5975, 0.7, 1.535),
    (4.3607, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4722, None),  # 17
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
lens = build(ROWS, angle=50.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

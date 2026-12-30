"""Telephoto lens with aspheric surfaces, 5 elements, 18.092 mm, f/2.79. RayOptics 0.9.12.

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
EPD = 1.80919  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (6.95887, 0.00352837, -0.00140545, 0.00038279, -6.5501e-05, 7.17895e-06, -5.06399e-07, 2.04767e-08, -3.53482e-10, 0.0),
    2: (-99.0, -0.0024408, 0.000632684, 2.56686e-05, -2.54206e-05, 4.45855e-06, -4.33151e-07, 2.2238e-08, -4.59256e-10, 0.0),
    3: (-0.774349, -0.00561941, 0.0018873, -0.000287149, 2.90564e-05, -1.37549e-06, -3.18335e-08, 8.01255e-09, -3.52717e-10, 0.0),
    4: (92.1649, 0.00085003, -0.00103348, 0.0005834, -0.000135156, 1.88824e-05, -1.4026e-06, 3.25951e-08, 7.86255e-10, 0.0),
    5: (19.8938, 0.00650284, -0.00413264, 0.00224906, -0.000748883, 0.000165947, -2.35572e-05, 1.88555e-06, -6.39441e-08, 0.0),
    6: (0.709562, 0.00775058, -0.00503802, 0.00302298, -0.00109668, 0.000266265, -3.46771e-05, 9.19094e-07, 1.75374e-07, 0.0),
    7: (-52.3983, 0.00761718, -0.0110163, 0.00391688, -0.000172065, -0.00021719, 5.7618e-05, -5.91436e-06, 2.24513e-07, 0.0),
    8: (8.52368, 0.0133758, -0.0172497, 0.00517052, 0.000424496, -0.000565052, 0.000127597, -1.2496e-05, 4.39734e-07, 0.0),
    9: (12.1789, 0.00306322, -0.00729886, 0.00186909, -0.000472467, 0.000433921, -0.000212453, 4.75443e-05, -4.94497e-06, 1.76065e-07),
    10: (52.1938, -0.00207262, -0.00182267, 0.000191543, -0.00017578, 0.000253487, -0.000123511, 2.85949e-05, -3.31886e-06, 1.54964e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.1601, 0.4463, 1.535),  # 1
    (74.941, 0.05, None),
    (4.0675, 2.3596, 1.535),
    (-29.8766, 0.7725, None),
    (-29.7138, 1.1143, 1.634),  # 5
    (4.2657, 2.2759, None),
    (30.3676, 0.5, 1.567),
    (11.3462, 0.467, None),
    (14.9531, 0.6544, 1.661),
    (-43.1282, 6.0, None),  # 10
    (0.0, 0.11, 1.5231),
    (0.0, 2.0631, None),  # 12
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
lens = build(ROWS, angle=10.9)
out["ih"] = chief_ray_height(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

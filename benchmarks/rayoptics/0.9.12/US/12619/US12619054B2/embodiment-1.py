"""Telephoto lens with aspheric surfaces, 5 elements, 18.099 mm, f/2.79. RayOptics 0.9.12.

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
EPD = 1.80986  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.0022051, -0.000796835, 0.000260586, -4.83515e-05, 5.2216e-06, -3.34734e-07, 1.13562e-08, -1.50087e-10, 0.0),
    2: (99.0, -0.000823429, 0.000174659, 7.7728e-05, -2.84319e-05, 4.1063e-06, -3.30168e-07, 1.38984e-08, -2.33582e-10, 0.0),
    3: (-0.514326, -0.0019415, 0.000959243, -0.000149559, 1.32513e-05, -1.31616e-07, -6.64425e-08, 5.28428e-09, -1.21721e-10, 0.0),
    4: (99.0, 0.00163444, 0.000162629, -3.79072e-05, 5.11571e-06, 2.62743e-06, -5.13617e-07, 2.3739e-08, -1.68824e-10, 0.0),
    5: (99.0, 0.000819553, 0.000637131, -0.000248784, 2.807e-05, 1.94727e-05, -7.18439e-06, 9.08049e-07, -4.17128e-08, 0.0),
    6: (0.638173, 0.00167548, 0.00042052, 0.000569582, -0.000553044, 0.000288425, -7.7237e-05, 1.03484e-05, -5.52652e-07, 0.0),
    7: (12.4296, -0.000872991, -0.00345826, 0.00310747, -0.00149434, 0.000462873, -8.66113e-05, 8.6508e-06, -3.49993e-07, 0.0),
    8: (11.7354, 0.00326746, -0.00929923, 0.00612416, -0.00248627, 0.000678162, -0.000115671, 1.09186e-05, -4.69665e-07, 0.0),
    9: (15.1656, 0.00223324, -0.0066904, 0.00238113, -0.000265765, -0.000194569, 0.000113962, -2.91164e-05, 3.85114e-06, -2.23841e-07),
    10: (-99.0, -0.0010198, -0.00243601, 0.000675628, -0.000205563, 8.9904e-05, -3.79189e-05, 9.68675e-06, -1.30802e-06, 7.01228e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (336.6808, 0.445, 1.535),  # 1
    (120.827, 0.05, None),
    (3.6593, 2.7391, 1.535),
    (707.8568, 0.54, None),
    (-68.6152, 0.6243, 1.634),  # 5
    (4.1505, 2.7614, None),
    (44.0441, 0.5, 1.567),
    (13.0481, 0.3174, None),
    (15.5931, 0.5455, 1.661),
    (-42.8125, 6.0, None),  # 10
    (0.0, 0.11, 1.5231),
    (0.0, 2.1812, None),  # 12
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

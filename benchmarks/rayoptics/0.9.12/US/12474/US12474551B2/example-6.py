"""US12474551B2/example-6: camera lens, 11 elements, 29.251 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 29.251 / 2.9
HALF_FIELD = 25.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.65563, 1.0, (1.51633, 64.06)),  # 1
    (8.94853, 2.633, None),
    (-25.65871, 0.81, (1.56888, 62.96)),
    (-95.23897, 0.5, None),
    (25.62963, 2.092, (1.963, 24.11)),  # 5
    (-262.05142, 2.26, None),
    (0.0, 1.5, None),  # 7: stop
    (91.28771, 3.395, (1.497, 81.54)),
    (-15.15289, 2.789, None),
    (-10.00099, 1.0, (1.76182, 26.52)),  # 10
    (32.25006, 4.496, (1.53775, 74.7)),
    (-18.10424, 0.955, None),
    (43.48898, 5.168, (1.6935, 53.18)),
    (-13.99085, 2.0, None),
    (116.56839, 1.941, (1.98613, 16.48)),  # 15
    (-51.78595, 0.501, None),
    (-55.9932, 1.688, (1.53172, 48.85)),
    (-30.04819, 0.85, (1.95375, 32.32)),
    (16.59192, 13.13, None),
    (-1096.52108, 4.922, (1.58313, 59.38)),  # 20
    (-27.93668, 16.409, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.078, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 3.5721666e-05, 0.0, -4.4782599e-06, 0.0, 5.8683211e-08, 0.0, 2.6091019e-09, 0.0, -1.176718e-10, 0.0, 1.629588e-12, 0.0, -6.9679115e-15, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -2.3772998e-05, 0.0, -5.4614146e-06, 0.0, -4.3860468e-08, 0.0, 1.0885434e-08, 0.0, -4.3971042e-10, 0.0, 7.2655228e-12, 0.0, -4.4889624e-14, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.7424663e-05, 0.0, -6.1746262e-08, 0.0, 2.9791638e-09, 0.0, -5.7675988e-11, 0.0, 5.0174857e-14, 0.0, 8.6868361e-15, 0.0, -6.9305614e-17, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.1745374e-05, 0.0, -2.4984173e-08, 0.0, 2.1310461e-09, 0.0, -4.165935e-11, 0.0, 2.4840486e-13, 0.0, 3.3050971e-15, 0.0, -3.6176482e-17, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 2.0455267e-05, 5.3107426e-07, 7.8950982e-08, -8.5116085e-09, 2.8338325e-10, 1.4660928e-11, -6.0191945e-13, -6.3063602e-14, 3.7470555e-15, -4.1136064e-16, -1.2186689e-16, -3.3380469e-18, 1.3120292e-19, 3.4609237e-20, 6.4513986e-21, 7.7468012e-22, -7.5394013e-23),
    21: (0.0, 1.302699e-05, 2.1150546e-06, -8.5152482e-08, -1.1211141e-08, 8.7783067e-10, 3.2300887e-11, 1.3058032e-12, -1.8476174e-13, -1.0328949e-14, -1.6089639e-15, -2.2880847e-17, -2.3576898e-18, 8.50418e-19, 1.1330521e-20, 1.5810451e-21, 2.06778e-22, -1.8348151e-23),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

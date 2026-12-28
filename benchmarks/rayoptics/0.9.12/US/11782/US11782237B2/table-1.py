"""US11782237B2/table-1: camera lens, 6 elements, 11.54 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.54 / 2.22
HALF_FIELD = 32.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.68, None),  # 1: stop
    (6.686, 0.869, (1.5444, 55.82)),
    (-9.31, 0.053, None),
    (7.968, 0.37, (1.64, 23.54)),
    (4.177, 0.325, None),  # 5
    (-5.506, 0.326, (1.5444, 55.82)),
    (-18.591, 0.03, None),
    (8.224, 0.345, (1.64, 23.54)),
    (7.443, 0.551, None),
    (7.898, 0.881, (1.5444, 55.82)),  # 10
    (-14.125, 6.2, None),
    (-11.627, 2.302, (1.5444, 55.82)),
    (10.005, 0.789, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-1.3437, -1.5536e-03, -2.1814e-04, -5.2204e-05, 1.2918e-05, -2.6322e-06, 1.6917e-07, 0.0, 0.0),
    3: (-2.9453, 6.321e-03, -1.7179e-03, 4.2092e-04, -8.5913e-05, 1.025e-05, -7.0759e-07, 2.3418e-08, 0.0),
    4: (-53.541, -7.0062e-03, -1.6288e-03, 5.7945e-04, -6.2548e-05, 4.5028e-08, 5.3316e-07, -3.086e-08, 0.0),
    5: (-12.605, -7.059e-03, -4.0186e-04, 2.4459e-04, -4.8338e-05, 1.1826e-05, -1.6873e-06, 8.3532e-08, 0.0),
    6: (0.30483, 3.8612e-02, -9.8656e-03, 2.6323e-03, -6.2004e-04, 1.0376e-04, -9.4894e-06, 3.3123e-07, 0.0),
    7: (-105.0, 2.7458e-02, -1.2052e-02, 3.7483e-03, -8.8959e-04, 1.424e-04, -1.292e-05, 4.7713e-07, 0.0),
    8: (-2.3143, -1.086e-02, 2.315e-03, 7.7643e-04, -3.2449e-04, 5.7035e-05, -5.6157e-06, 2.269e-07, 0.0),
    9: (0.589, -1.6647e-02, 5.6862e-03, -5.8196e-04, 7.8285e-05, -1.5366e-05, 1.165e-06, -3.3971e-08, 0.0),
    10: (6.4645, -7.2346e-03, 5.7069e-04, 2.1933e-04, -7.0607e-05, 1.2945e-05, -1.302e-06, 3.5595e-08, 0.0),
    11: (-6.7262, 2.1573e-03, -1.875e-04, 3.3696e-04, -1.1731e-04, 2.961e-05, -3.7316e-06, 1.7736e-07, 0.0),
    12: (0.67997, -4.1925e-03, 3.3408e-04, -3.5891e-05, 2.7299e-06, -1.1609e-07, 2.7001e-09, -2.699e-11, 0.0),
    13: (-32.136, -1.3375e-03, 6.5269e-05, -2.3302e-06, 3.9282e-08, -2.4623e-10, -2.3444e-12, 6.5758e-14, -4.1038e-16),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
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

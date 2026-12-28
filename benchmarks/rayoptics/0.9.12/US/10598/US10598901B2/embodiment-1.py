"""US10598901B2/embodiment-1: miniature camera lens, 6 elements, 4.05 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.05 / 2.2
HALF_FIELD = 43.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.102, 0.412, (1.5449, 55.93)),
    (10.855, 0.04, None),
    (4.663, 0.25, (1.8081, 22.76)),
    (3.436, 0.391, None),  # 5
    (-3.904, 0.23, (1.6713, 19.24)),
    (-12.807, 0.062, None),
    (7.573, 0.493, (1.713, 53.87)),
    (-11.746, 0.772, None),
    (13.058, 0.598, (1.5352, 56.09)),  # 10
    (-2.222, 0.815, None),
    (-1.61, 0.31, (1.5352, 56.09)),
    (6.774, 0.13, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14191, 1.3972e-02, 7.6821e-03, -1.2686e-02, 1.8541e-02, -4.6133e-03, -2.3693e-03, 3.6673e-03),
    3: (-48.777, 9.0196e-03, -1.6509e-03, 2.0747e-02, -3.6156e-04, -1.1507e-02, 1.0042e-02, 6.8687e-03),
    4: (-16.811, -2.8275e-02, -5.087e-03, 1.4637e-02, 1.026e-02, -5.6307e-04, -2.8711e-03, 1.6246e-03),
    5: (0.35821, -6.1776e-02, -1.1208e-02, 1.243e-04, 2.5529e-03, 3.1062e-03, 5.8363e-03, -9.8756e-03),
    6: (9.7293, -1.4901e-02, -2.067e-02, -2.1562e-02, 4.388e-03, -8.6344e-03, -1.3383e-02, 1.6952e-02),
    7: (58.528, -3.6852e-02, 4.3914e-02, 1.4907e-02, -2.0548e-02, 1.391e-03, -2.6834e-03, 2.9037e-03),
    8: (2.3986, -9.612e-02, 5.2648e-02, -2.1227e-03, -2.5709e-03, -1.1028e-04, -2.3508e-04, 3.1055e-04),
    9: (-7.5964, -6.9137e-02, -2.1373e-03, -7.6175e-04, 3.4153e-03, -3.3817e-04, 1.5444e-04, 1.9559e-04),
    10: (43.265, -2.5056e-02, 3.5755e-03, -3.7371e-03, 2.3755e-04, -2.6128e-05, -9.5805e-09, 2.4634e-06),
    11: (-0.36667, 3.1766e-02, 4.8717e-03, -1.8983e-03, 2.6885e-04, -3.0586e-06, -3.4875e-07, -2.1374e-07),
    12: (-3.0073, -3.9888e-02, 8.2808e-03, 1.3779e-04, -6.6352e-05, -7.2918e-06, 1.3143e-06, -4.455e-08),
    13: (3.6248, -3.083e-02, 3.3822e-03, -2.7186e-04, 4.6251e-06, -4.3428e-06, 8.1026e-07, -4.2729e-08),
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

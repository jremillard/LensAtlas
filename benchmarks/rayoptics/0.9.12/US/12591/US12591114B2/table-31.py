"""US12591114B2/table-31: camera lens, 9 elements, 14.464 mm, f/1.645. RayOptics 0.9.12.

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
EPD = 14.464 / 1.645
HALF_FIELD = 17.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.6921, 1.9977, (1.63, 35.7)),  # 1
    (50.7814, 1.3, None),
    (19.3855, 3.6768, (1.68, 31.1)),
    (58.8745, 0.3124, None),
    (0.0, 0.3301, None),  # 5: stop
    (14.2056, 4.9617, (1.44, 95.1)),
    (-14.2056, 0.1, None),
    (10.3555, 3.4962, (1.59, 61.2)),
    (36.5383, 0.005, (1.54, 56.1)),
    (36.5383, 0.9, (1.69, 31.2)),  # 10
    (8.5607, 0.005, (1.54, 56.1)),
    (8.5607, 3.5422, (1.69, 53.3)),
    (11.6616, 1.9201, None),
    (-115.0595, 3.0458, (1.68, 31.1)),
    (18.1402, 1.0, None),  # 15
    (0.0, 0.55, (1.52, 64.2)),
    (0.0, 1.5534, None),
    (0.0, 0.5, (1.52, 64.2)),
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-2.1907, -8.0339e-05, -4.2526e-06, 1.1678e-09, 1.8612e-09, -7.1812e-12, -2.7891e-12, 6.1277e-14),
    4: (-112.563, 5.3348e-05, -4.375e-06, 5.9617e-08, -1.3891e-09, 1.021e-10, -2.5134e-12, 2.5355e-14),
    14: (111.7484, -1.9511e-03, 1.1417e-05, -2.7185e-06, 1.474e-07, 9.2394e-10, -4.525e-10, 1.1557e-11),
    15: (3.8345, -1.1148e-03, -9.145e-06, 4.8271e-06, -4.7667e-07, 2.39e-08, -5.2999e-10, 2.9502e-12),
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
# From surface 15, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

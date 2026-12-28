"""US12591114B2/table-15: camera lens, 7 elements, 14.46 mm, f/1.645. RayOptics 0.9.12.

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
EPD = 14.46 / 1.645
HALF_FIELD = 15.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.5627, 1.7534, (1.63, 35.71)),  # 1
    (50.5661, 1.3, None),
    (19.2849, 3.6768, (1.68, 31.09)),
    (70.1367, 0.3124, None),
    (0.0, 0.3501, None),  # 5: stop
    (14.141, 4.8294, (1.44, 95.1)),
    (-14.141, 0.1, None),
    (10.3861, 3.4683, (1.59, 61.25)),
    (44.4133, 0.9, (1.69, 31.16)),
    (8.5607, 3.5122, (1.69, 53.35)),  # 10
    (11.4416, 1.856, None),
    (-91.6396, 2.8916, (1.68, 31.09)),
    (18.1821, 1.0, None),
    (0.0, 0.55, (1.52, 64.21)),
    (0.0, 1.5749, None),  # 15
    (0.0, 0.5, (1.52, 64.21)),
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-1.9883, -7.8123e-05, -4.2778e-06, -1.7038e-10, 1.8096e-09, -8.7209e-12, -2.8868e-12, 5.7061e-14),
    4: (-126.1065, 5.166e-05, -4.4125e-06, 5.7603e-08, -1.4782e-09, 9.8617e-11, -2.6412e-12, 2.0821e-14),
    12: (111.7484, -2.1236e-03, 4.6351e-06, -2.6601e-06, 1.7262e-07, 2.3326e-09, -4.2426e-10, 7.1339e-12),
    13: (0.4386, -1.1904e-03, -9.9344e-06, 4.8754e-06, -4.7095e-07, 2.4134e-08, -5.2654e-10, 2.7616e-12),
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
# From surface 13, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

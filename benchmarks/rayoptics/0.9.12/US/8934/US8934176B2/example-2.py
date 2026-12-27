"""US8934176B2/example-2: camera lens, 11 elements, 10.3 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 10.3 / 3.51
HALF_FIELD = 39.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.2784, 1.3, (1.85135, 40.1)),  # 1
    (8.9447, 5.3, None),
    (-301.3986, 1.0, (1.883, 40.76)),
    (12.6615, 1.06, None),
    (18.9306, 1.56, (1.76346, 26.38)),  # 5
    (27.0707, 1.36, None),
    (18.2904, 2.18, (1.86074, 23.06)),
    (58.5517, 21.1546, None),
    (16.7318, 1.39, (1.85135, 40.1)),
    (11.1081, 1.81, (1.5809, 57.73)),  # 10
    (676.4968, 4.0108, None),
    (0.0, 1.0, None),  # 12: stop
    (134.3575, 1.83, (1.75197, 47.49)),
    (-10.035, 1.0, (1.83781, 31.56)),
    (-34.0385, 1.8, None),  # 15
    (13.9946, 1.35, (1.77377, 47.17)),
    (24.7571, 2.13, None),
    (-54.0166, 0.8, (1.8937, 35.17)),
    (9.5527, 1.8, (1.73077, 40.5)),
    (-53.9739, 20.738833, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8399, 9.134e-05, 4.5205e-07, 5.5818e-09, -2.4977e-11),
    9: (-4.5386, 1.0402e-04, -8.0989e-07, 1.5095e-08, -1.1446e-10),
    16: (-1.0568, 1.5624e-04, 1.5318e-06, 1.2547e-08, 0.0),
    20: (0.0, 1.9868e-04, 1.8409e-06, 9.4693e-08, -1.4396e-09),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

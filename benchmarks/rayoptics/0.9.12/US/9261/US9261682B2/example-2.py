"""US9261682B2/example-2: camera lens, 16 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 40.8 / 2.88
HALF_FIELD = 14.765

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (224.1379, 4.079, (1.48749, 70.23)),  # 1
    (-385.1974, 0.15, None),
    (57.8744, 5.093, (1.497, 81.54)),
    (133.205, 0.15, None),
    (67.9609, 2.5, (1.90366, 31.32)),  # 5
    (44.2704, 1.949, None),
    (45.7334, 6.628, (1.497, 81.54)),
    (263.9719, 0.845, None),
    (128.255, 5.588, (1.91082, 35.25)),
    (-47.3, 1.6, (1.697, 48.52)),  # 10
    (23.9824, 2.664, (1.92286, 18.9)),
    (30.5465, 5.39, None),
    (-36.0447, 1.5, (1.83481, 42.71)),
    (119.358, 40.03, None),
    (0.0, 1.25, None),  # 15: stop
    (26.4663, 3.984, (1.7725, 49.6)),
    (85.0893, 2.668, None),
    (22.5884, 5.73, (1.43875, 94.93)),
    (-213.4986, 0.538, None),
    (1058.5517, 1.4, (1.90366, 31.32)),  # 20
    (23.75, 3.082, None),
    (18.1277, 4.245, (1.497, 81.54)),
    (43.4126, 0.15, None),
    (18.1696, 3.319, (1.58313, 59.38)),
    (-1988.2486, 2.006, None),  # 25
    (-178.193, 1.2, (1.7432, 49.29)),
    (15.3626, 5.835, None),
    (217.1212, 1.2, (1.58313, 59.38)),
    (37.0521, 3.451, None),
    (43.3556, 4.912, (1.8061, 40.88)),  # 30
    (-51.7168, 25.308, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.1539, -1.7974e-05, 9.726e-08, -5.2928e-10, 8.7249e-12),
    25: (0.0, 4.5095e-05, 3.7225e-08, 8.2034e-10, 2.7708e-12),
    26: (0.0, -1.1341e-05, -6.1677e-08, 3.5886e-09, -2.9499e-11),
    27: (-1.0873, 3.0008e-06, 7.934e-08, 8.476e-10, -1.0821e-11),
    28: (0.0, 1.2835e-05, -5.628e-09, 0.0, 0.0),
    29: (1.5494, 4.4391e-06, -1.9963e-08, 0.0, 0.0),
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

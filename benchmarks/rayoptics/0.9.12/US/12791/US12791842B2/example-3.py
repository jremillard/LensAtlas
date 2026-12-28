"""US12791842B2/example-3: camera lens, 10 elements, 28.805 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.805 / 2.07
HALF_FIELD = 37.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.41078, 1.0, (1.48749, 70.31)),  # 1
    (16.22403, 3.6, None),
    (-70.24185, 1.3, (1.82115, 24.06)),
    (148.16663, 0.2, None),
    (20.51937, 4.0, (1.883, 40.66)),  # 5
    (-32.92528, 1.1, (1.5927, 35.27)),
    (65.09547, 2.0, None),
    (0.0, 4.0, None),  # 8: stop
    (44.7511, 3.3, (2.001, 29.12)),
    (-20.22294, 0.8, (1.7552, 27.57)),  # 10
    (61.74745, 4.4, None),
    (-12.31509, 0.9, (1.84666, 23.8)),
    (-49.27479, 0.2, None),
    (-1190.5497, 6.3, (1.76802, 49.23)),
    (-19.49783, 3.5, None),  # 15
    (76.50071, 4.7, (1.77377, 47.18)),
    (-42.68869, 4.6, None),
    (-34.74758, 1.2, (1.64769, 33.73)),
    (714.84773, 10.0, None),
    (0.0, 1.6, (1.5168, 63.88)),  # 20
    (0.0, 0.800082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.81302e-05, 1.79518e-07, 0.0, 0.0),
    4: (0.0, -2.3236e-05, 2.17814e-07, 2.83578e-10, 0.0),
    15: (0.0, -3.48371e-06, 1.39242e-08, 1.83753e-10, 2.97697e-13),
    17: (0.0, 2.81807e-05, -1.57952e-08, 4.54301e-11, -1.20045e-13),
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

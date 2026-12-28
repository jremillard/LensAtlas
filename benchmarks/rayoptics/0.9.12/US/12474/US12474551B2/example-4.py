"""US12474551B2/example-4: camera lens, 9 elements, 30.846 mm, f/3.6. RayOptics 0.9.12.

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
EPD = 30.846 / 3.6
HALF_FIELD = 23.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.48558, 1.22, (1.58313, 59.38)),  # 1
    (10.15267, 1.429, None),
    (184.53951, 0.81, (1.95375, 32.32)),
    (29.40389, 2.246, None),
    (25.86823, 4.614, (1.95906, 17.47)),  # 5
    (225.71336, 2.055, None),
    (0.0, 1.621, None),  # 7: stop
    (33.80869, 7.5, (1.497, 81.54)),
    (-14.14553, 0.672, None),
    (-14.49127, 1.0, (1.80809, 22.76)),  # 10
    (35.16723, 3.46, (1.497, 81.54)),
    (-27.3005, 0.849, None),
    (42.33634, 4.838, (1.8061, 40.73)),
    (-17.05218, 1.5, None),
    (90.99998, 1.619, (1.95906, 17.47)),  # 15
    (-79.92672, 0.512, None),
    (-73.8699, 0.85, (1.8061, 40.73)),
    (14.95017, 32.23, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.095, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 6.0854202e-04, 0.0, -1.0352729e-05, 0.0, 1.0392103e-07, 0.0, 7.74513e-10, 0.0, -1.4189941e-11, 0.0, -8.683491e-13, 0.0, 2.0065945e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 7.2796878e-04, 0.0, -5.0623487e-06, 0.0, -1.174389e-07, 0.0, 4.4114491e-09, 0.0, -9.7654559e-11, 0.0, 1.087536e-11, 0.0, -2.3698148e-13, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.6000323e-05, 0.0, 2.0272118e-07, 0.0, -2.672253e-09, 0.0, 3.0845712e-12, 0.0, -6.3261887e-13, 0.0, 2.0777713e-14, 0.0, -1.4830036e-16, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 4.168044e-05, 0.0, -3.3537298e-08, 0.0, 3.1500249e-09, 0.0, -8.1633195e-11, 0.0, 5.3989425e-13, 0.0, 1.7921256e-15, 0.0, -3.4267169e-18, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 1.0997974e-05, -1.5978941e-07, -9.0914574e-08, -6.6929895e-09, 4.9982165e-10, -6.6743409e-10, 1.985036e-10, -2.7320203e-11, 1.409813e-13, 1.0574036e-13, 3.2846175e-14, -4.1184101e-15, -4.9817834e-16, -7.3092979e-17, 5.7873443e-17, -2.8923142e-18, -3.1104734e-19),
    18: (0.0, 8.6642618e-06, 9.593566e-07, -5.793608e-08, -8.2467127e-09, -4.6271758e-10, -9.0298485e-11, -6.4503441e-11, -5.2438361e-12, -6.7176783e-13, -7.0657278e-14, 2.5785519e-15, 8.7972245e-16, 7.8269854e-16, 3.7539496e-16, 4.0005258e-17, -1.067555e-17, -4.5991435e-19),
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

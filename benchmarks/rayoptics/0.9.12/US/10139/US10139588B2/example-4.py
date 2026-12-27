"""US10139588B2/example-4: wide-angle lens, 10 elements, 5.219 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.219 / 2.79
HALF_FIELD = 47.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.02839, 3.507, (1.85001, 42.99)),  # 1
    (9.78646, 3.847, None),
    (-300.80908, 2.328, (1.61881, 63.86)),
    (13.71578, 2.692, None),
    (61.61008, 3.76, (1.51999, 51.28)),  # 5
    (-44.74492, 0.873, None),
    (20.47485, 1.0, (1.85001, 42.99)),
    (8.90136, 6.921, None),
    (32.47988, 3.302, (1.7275, 28.62)),
    (-22.04767, 7.649, None),  # 10
    (0.0, 1.498, None),  # 11: stop
    (-12109.84222, 2.542, (1.58157, 61.87)),
    (-16.26277, 0.2, None),
    (374.10601, 4.379, (1.85001, 25.39)),
    (19.83154, 0.2, None),  # 15
    (16.33005, 5.03, (1.53342, 63.73)),
    (-8.50304, 2.887, (1.85, 22.5)),
    (-24.6194, 0.2, None),
    (25.71531, 4.553, (1.58313, 59.44)),
    (-24.40781, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.343, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -7.7249405e-20, 9.7609689e-04, 1.6859674e-05, -2.1900657e-05, -4.815907e-07, 4.118764e-07, 1.4451245e-08, -6.8752759e-09, -2.9653851e-10, 9.4176188e-11, 3.8333992e-12, -9.5825786e-13, -3.1573376e-14, 6.5373155e-15, 1.5044117e-16, -2.6676862e-17, -3.1139831e-19, 4.9716794e-20),
    4: (0.0, -1.2109924e-19, 8.7218007e-04, 6.4875907e-05, -2.1759689e-05, -2.27556e-06, 3.205456e-07, 4.100335e-08, -4.1202298e-09, -3.9921052e-10, 5.6030544e-11, -2.2351892e-12, -1.2804451e-12, 1.1024368e-13, 2.2457018e-14, -1.1077057e-15, -1.9650344e-16, 3.597214e-18, 6.7406876e-19),
    19: (0.0, 2.6020852e-19, -9.0366952e-05, -1.8275671e-05, 6.8332594e-06, 7.2054807e-07, -8.4666672e-07, 7.2989016e-08, 3.2321192e-08, -4.6958756e-09, -6.5329759e-10, 1.1325232e-10, 8.5118555e-12, -1.3947932e-12, -7.6828556e-14, 8.7160323e-15, 4.3490773e-16, -2.1918723e-17, -1.1075058e-18),
    20: (0.0, 4.98733e-19, 1.0471714e-05, -1.7309504e-05, 4.3375959e-08, 2.2923868e-06, -4.6174299e-07, -5.1157975e-08, 1.9900536e-08, 1.1904386e-10, -4.0916173e-10, 1.4598327e-11, 4.1323605e-12, -2.6516002e-13, -1.2032563e-14, 1.8936448e-15, -9.9050806e-17, -5.0113156e-18, 6.047954e-19),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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

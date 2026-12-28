"""US11480773B2/embodiment-2: miniature camera lens, 5 elements, 3.76 mm, f/2.27. RayOptics 0.9.12.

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
EPD = 3.76 / 2.27
HALF_FIELD = 39.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.245, None),  # 1: stop
    (1.275, 0.45, (1.5444, 55.82)),
    (5.465, 0.156, None),
    (-165.615, 0.209, (1.6613, 20.37)),
    (4.25, 0.295, None),  # 5
    (9.996, 0.201, (1.6613, 20.37)),
    (10.774, 0.599, None),
    (-5.505, 0.792, (1.5444, 55.82)),
    (-0.736, 0.191, None),
    (-2.44, 0.201, (1.5444, 55.82)),  # 10
    (1.045, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.796, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.099497, 5.9468e-02, -4.961e-01, 2.0187e+00, -4.6619e+00, 5.8127e+00, -3.5612e+00, 6.6377e-01),
    3: (34.641, -9.8547e-02, 3.9166e-01, -1.8263e+00, 4.8085e+00, -7.6566e+00, 6.5749e+00, -2.5431e+00),
    4: (199.71, 9.3877e-02, -1.8853e-01, 1.528e+00, -4.3052e+00, 6.926e+00, -6.0385e+00, 2.2283e+00),
    5: (20.936, -4.7347e-02, 1.2108e+00, -6.0293e+00, 2.0576e+01, -4.0508e+01, 4.2644e+01, -1.8064e+01),
    6: (88.538, -6.1026e-01, 3.521e+00, -2.1635e+01, 7.4951e+01, -1.4853e+02, 1.565e+02, -6.8131e+01),
    7: (98.651, -4.3638e-02, -1.2296e+00, 4.3854e+00, -8.7321e+00, 9.8416e+00, -5.6727e+00, 1.2525e+00),
    8: (11.779, -1.1463e-01, 1.4858e-01, -2.1256e-01, 8.5964e-02, 5.4646e-02, -4.5383e-02, 8.3527e-03),
    9: (-1.0378, 5.8715e-01, -9.8048e-01, 1.0982e+00, -8.4128e-01, 3.9848e-01, -1.0034e-01, 1.0155e-02),
    10: (-35.993, -6.8849e-02, -3.5317e-02, 5.6817e-02, -2.7287e-02, 6.4884e-03, -7.691e-04, 3.6271e-05),
    11: (-10.083, -1.0478e-01, 5.8336e-02, -2.598e-02, 7.3332e-03, -1.2742e-03, 1.2062e-04, -4.6405e-06),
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

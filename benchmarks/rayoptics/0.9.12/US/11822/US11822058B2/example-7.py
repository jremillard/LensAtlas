"""US11822058B2/example-7: wide-angle lens, 6 elements, 1.04 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 1.04 / 2.44
HALF_FIELD = 79.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4805, (1.544, 55.93)),  # 1
    (0.6024, 0.4761, None),
    (0.8519, 0.508, (1.639, 23.52)),
    (1.3654, 0.1932, None),
    (0.0, -0.0272, None),  # 5: stop
    (1.6268, 0.403, (1.544, 55.93)),
    (-1.0949, 0.0798, None),
    (-1.8865, 0.23, (1.671, 19.24)),
    (9.2805, 0.0333, None),
    (-22.566, 0.4, (1.535, 55.69)),  # 10
    (-0.9143, 0.03, None),
    (1.6666, 0.5087, (1.535, 55.69)),
    (1.3797, 0.3, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5251, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.925564e-02, -1.489892e-02, 2.080266e-03, -3.266468e-05, -2.554786e-05, 6.13975e-06, -6.750909e-07),
    2: (-1.016862, 1.850613e-02, -3.152474e-01, 2.108819e+00, -3.530468e+00, 6.804484e-01, 1.96844e+00, -1.008678e+00),
    3: (0.0, -2.438335e-01, -1.367566e-01, 1.979e+00, -4.392687e+00, -3.2901e+00, 2.381291e+01, -2.565881e+01),
    4: (0.0, 2.793163e-01, 1.801369e+00, 6.106182e+00, 2.617795e+01, -4.365542e+02, 1.629976e+03, 0.0),
    6: (0.0, 3.498566e-01, -2.722103e+01, 7.750844e+02, -1.083796e+04, 7.200428e+04, -1.856668e+05, 0.0),
    7: (0.0, -6.390218e-01, -4.915093e+00, 6.364942e+01, -6.802052e+02, 3.06465e+03, -5.256832e+03, 0.0),
    8: (10.81619, -9.885094e-01, 1.690486e+00, -3.524127e+00, -2.547145e+01, -1.102253e+02, 8.6928e+02, 8.360693e+01),
    9: (0.0, -5.958257e-01, 8.677768e-01, -6.33968e-01, -1.278834e+00, 3.304414e-01, -9.808301e+00, 2.69977e+01),
    10: (0.0, 3.435204e-01, -2.134236e-01, -6.415994e-01, 2.729038e+00, -1.896232e+00, -7.310277e+00, 5.078755e+00),
    11: (0.0, 4.03706e-01, 8.523969e-01, 1.370713e-01, 3.326611e-01, -1.375531e+00, -3.30482e+00, 4.523212e+00),
    12: (0.0, -4.524146e-01, 2.734536e-01, -1.661713e-01, 1.305815e-01, -3.134793e-02, -4.201607e-02, 6.853848e-03),
    13: (-0.04784601, -3.930506e-01, 1.381048e-01, -1.043767e-02, -4.078286e-02, 6.705193e-03, 9.89214e-03, -4.33008e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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

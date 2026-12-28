"""US11726300B2/example-1: miniature camera lens, 5 elements, 5.8 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 5.8 / 2.6
HALF_FIELD = 24.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4198, 0.9, (1.544, 55.93)),  # 1
    (25.4659, 0.0531, None),
    (7.0447, 0.24, (1.661, 20.37)),
    (2.2565, 0.2275, None),
    (0.0, -0.044, None),  # 5: stop
    (3.3654, 0.26, (1.535, 55.69)),
    (2.1197, 1.5701, None),
    (-13.288, 0.5726, (1.671, 19.24)),
    (-5.623, 0.2372, None),
    (-2.9044, 0.3786, (1.535, 55.69)),  # 10
    (-13.4132, 0.6102, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.1142, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.006588456, -1.361478e-03, 1.159582e-04, -5.16916e-03, 2.829951e-03, -2.686879e-03, 1.225598e-03, -5.995164e-04, 0.0, 0.0),
    2: (0.0, 5.021949e-03, 1.816469e-02, 2.413699e-02, -3.660923e-02, -6.71878e-03, 3.253793e-02, -1.373917e-02, 0.0, 0.0),
    3: (0.0, 2.369351e-03, 1.608441e-01, -2.992783e-01, 7.725731e-01, -1.256259e+00, 1.061501e+00, -3.511328e-01, 0.0, 0.0),
    4: (1.700524, 3.075795e-02, 4.865807e-01, -2.415816e+00, 1.012343e+01, -2.179693e+01, 2.352764e+01, -9.157153e+00, 0.0, 0.0),
    6: (0.0, 6.473803e-02, -4.368833e-01, 3.621573e+00, -1.508344e+01, 3.504419e+01, -4.255383e+01, 2.127053e+01, 1.719063e-01, 0.0),
    7: (0.0, 8.92188e-02, -2.995977e-01, 1.401276e+00, -2.655455e+00, -2.502801e+00, 1.801201e+01, -2.6124e+01, 1.276e+01, 0.0),
    8: (0.0, -2.463007e-02, -2.500153e-02, 2.262694e-02, 2.579428e-02, -7.031459e-02, 5.788e-02, -2.323791e-02, 4.656122e-03, -3.729482e-04),
    9: (0.0, -5.04353e-02, -5.944369e-03, 5.632879e-02, -5.495915e-02, 2.323113e-02, -4.868683e-03, 5.195448e-04, -3.437988e-05, 2.182131e-06),
    10: (0.5203101, -2.368133e-01, 4.109573e-01, -3.685809e-01, 2.137729e-01, -8.304822e-02, 2.152856e-02, -3.561515e-03, 3.391224e-04, -1.412472e-05),
    11: (-78.84228, -2.271601e-01, 3.372931e-01, -2.931077e-01, 1.597987e-01, -5.663645e-02, 1.310494e-02, -1.923596e-03, 1.635383e-04, -6.147683e-06),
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

"""US11740435B2/example-10: miniature camera lens, 9 elements, 6.21 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 6.21 / 2.1
HALF_FIELD = 35.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.427, 0.548, (1.5443, 55.9)),  # 1: stop
    (2.474, 0.064, None),
    (2.476, 0.641, (1.5443, 55.9)),
    (-215.478, 0.035, None),
    (7.287, 0.251, (1.6707, 19.2)),  # 5
    (3.444, 0.5, None),
    (20.751, 0.349, (1.5443, 55.9)),
    (14.903, 0.06, None),
    (29.748, 0.428, (1.5443, 55.9)),
    (19.165, 0.212, None),  # 10
    (-15.066, 0.277, (1.5443, 55.9)),
    (-5.847, 0.042, None),
    (-15.434, 0.489, (1.5443, 55.9)),
    (-21.7, 0.231, None),
    (4.75, 0.46, (1.6707, 19.2)),  # 15
    (4.272, 0.413, None),
    (4.148, 0.986, (1.5443, 55.9)),
    (2.202, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.74, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.018, -4.268e-04, 5.148e-03, -7.741e-03, 6.436e-03, -3.489e-03, 9.056e-04, -9.412e-05),
    2: (-3.114, -3.402e-02, -9.737e-03, 6.019e-04, 1.385e-03, -3.609e-04, 6.127e-04, -1.733e-04),
    3: (-0.4823, -5.021e-02, -1.596e-02, 2.782e-03, 3.658e-04, 1.875e-03, -3.165e-04, -3.939e-05),
    4: (0.0, -9.654e-03, -9.466e-03, 6.526e-04, 4.026e-03, -1.916e-03, 2.964e-04, 2.642e-05),
    5: (-6.591, -7.958e-05, 6.189e-03, -6.764e-03, 4.756e-03, -3.713e-03, 1.846e-03, -3.495e-04),
    6: (-1.226, 5.632e-03, 1.345e-02, -1.072e-02, 2.333e-03, 6.445e-04, -2.637e-04, 1.31e-05),
    7: (0.0, -1.881e-02, -2.588e-02, 1.071e-02, -2.878e-03, -1.266e-03, 1.476e-03, -3.696e-04),
    8: (0.0, -4.157e-02, -2.047e-02, -1.631e-03, 3.638e-03, 1.125e-03, -1.044e-03, 5.77e-05),
    9: (0.0, -4.886e-02, 3.293e-03, 1.483e-03, 1.325e-03, -7.437e-04, -5.877e-06, -8.715e-05),
    10: (0.0, -5.838e-02, -8.703e-03, 1.63e-02, -7.844e-03, 1.967e-03, -2.399e-04, 2.451e-05),
    11: (0.0, -6.429e-02, 1.307e-03, 1.479e-03, 2.153e-03, -4.721e-04, 4.844e-05, -1.033e-05),
    12: (0.0, -1.237e-02, -7.861e-03, 1.64e-02, -7.614e-03, 1.785e-03, -2.699e-04, 1.904e-05),
    13: (0.0, 3.227e-02, -2.744e-02, 9.642e-03, -2.337e-03, 4.394e-04, -7.584e-05, 3.333e-06),
    14: (0.0, 6.303e-03, -1.473e-02, 1.789e-03, 1.05e-03, -2.797e-04, 2.159e-05, -3.684e-07),
    15: (0.0, -1.772e-02, -1.873e-02, 7.862e-03, -1.9e-03, 2.795e-04, -2.167e-05, 6.104e-07),
    16: (-15.06, -1.659e-02, -1.08e-02, 4.461e-03, -8.729e-04, 9.316e-05, -5.393e-06, 1.608e-07),
    17: (-50.84, -6.395e-02, -9.279e-04, 3.468e-03, -6.145e-04, 4.849e-05, -1.712e-06, 1.064e-08),
    18: (-9.014, -3.262e-02, 5.455e-03, -6.296e-04, 4.663e-05, -2.237e-06, 7.453e-08, -1.795e-09),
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

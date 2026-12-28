"""US11726300B2/example-2: miniature camera lens, 5 elements, 5.86 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 5.86 / 2.6
HALF_FIELD = 24.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4509, 0.8736, (1.544, 55.93)),  # 1
    (-16.7474, 0.03, None),
    (4.2508, 0.24, (1.661, 20.37)),
    (1.7886, 0.2226, None),
    (0.0, 0.1021, None),  # 5: stop
    (-13.2075, 0.26, (1.535, 55.69)),
    (7.0841, 1.4449, None),
    (-6.991, 0.6311, (1.671, 19.24)),
    (-3.9021, 0.1959, None),
    (-2.9179, 0.4149, (1.535, 55.69)),  # 10
    (0.0, 0.575, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.1002, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1653765, -5.825023e-03, -2.908529e-03, -6.649254e-03, 1.835901e-03, -1.657114e-03, 1.620813e-03, -8.679154e-04, 0.0, 0.0),
    2: (0.0, 2.863207e-02, 1.628884e-03, 2.55863e-02, -1.609026e-02, -1.412828e-02, 1.28466e-02, -1.342835e-03, 0.0, 0.0),
    3: (0.0, -7.328383e-02, 1.561475e-01, -1.942164e-01, 5.553624e-01, -9.555361e-01, 7.378946e-01, -2.166766e-01, 0.0, 0.0),
    4: (-1.936409, -3.031466e-02, 4.521889e-01, -1.907027e+00, 7.875217e+00, -1.684723e+01, 1.828901e+01, -8.119346e+00, 0.0, 0.0),
    6: (0.0, 1.871475e-01, -3.589476e-01, 3.10942e+00, -1.317657e+01, 2.989366e+01, -3.472133e+01, 1.594615e+01, 0.0, 0.0),
    7: (0.0, 1.644761e-01, 4.76177e-01, -2.403781e+00, 6.490712e+00, -9.698853e+00, 7.1e+00, -2e+00, 0.0, 0.0),
    8: (0.0, 2.871126e-02, -1.882317e-01, 2.934166e-01, -2.497614e-01, 1.157075e-01, -2.533e-02, -8.227054e-06, 1.074584e-03, -1.440677e-04),
    9: (0.0, 2.948014e-02, -1.739812e-01, 2.627345e-01, -2.183721e-01, 1.085475e-01, -3.287407e-02, 5.839352e-03, -5.380203e-04, 1.827723e-05),
    10: (0.1409764, -2.677537e-01, 5.258554e-01, -5.502525e-01, 3.528743e-01, -1.430033e-01, 3.692509e-02, -5.90208e-03, 5.33203e-04, -2.085291e-05),
    11: (0.0, -3.379741e-01, 5.449252e-01, -4.992399e-01, 2.801458e-01, -1.007212e-01, 2.337357e-02, -3.395015e-03, 2.811402e-04, -1.013249e-05),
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

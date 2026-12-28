"""US12474551B2/example-3: camera lens, 11 elements, 29.787 mm, f/3.6. RayOptics 0.9.12.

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
EPD = 29.787 / 3.6
HALF_FIELD = 24.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.31333, 1.3, (1.58313, 59.38)),  # 1
    (10.98845, 2.123, None),
    (1446.75612, 1.573, (1.74001, 28.29)),
    (25.83735, 3.123, None),
    (27.58823, 2.698, (1.95906, 17.47)),  # 5
    (259.84895, 1.737, None),
    (0.0, 2.125, None),  # 7: stop
    (30.62209, 7.253, (1.497, 81.54)),
    (-15.40905, 1.03, None),
    (-14.65057, 1.0, (1.80809, 22.76)),  # 10
    (37.3171, 3.46, (1.497, 81.54)),
    (-28.14856, 0.455, None),
    (46.2684, 4.343, (1.8061, 40.73)),
    (-17.13374, 1.5, None),
    (76.3938, 1.904, (1.95906, 17.47)),  # 15
    (-74.86224, 0.516, None),
    (-61.33297, 0.85, (1.8061, 40.73)),
    (15.39607, 11.429, None),
    (248.85615, 1.0, (1.95375, 32.32)),
    (28.88661, 5.338, (1.51742, 52.19)),  # 20
    (-49.34714, 16.521, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.087, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 5.9751485e-04, 0.0, -1.0132173e-05, 0.0, 1.0671768e-07, 0.0, 6.5801815e-10, 0.0, -1.2659866e-11, 0.0, -9.1519347e-13, 0.0, 2.2157934e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 7.2000969e-04, 0.0, -5.3026237e-06, 0.0, -1.0814026e-07, 0.0, 4.9168577e-09, 0.0, -1.0928645e-11, 0.0, 1.4171842e-12, 0.0, -8.5045392e-15, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -2.623115e-05, 0.0, 1.7993733e-07, 0.0, -2.1752522e-09, 0.0, -1.614085e-12, 0.0, -5.159325e-13, 0.0, 1.8603577e-14, 0.0, -1.3849944e-16, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 4.091145e-05, 0.0, -2.9243019e-08, 0.0, 2.8850724e-09, 0.0, -7.3435262e-11, 0.0, 4.8639212e-13, 0.0, 1.6795208e-15, 0.0, -5.9865271e-18, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 1.0977707e-05, -1.1315562e-07, -8.8793017e-08, -5.3686643e-09, 3.9823449e-10, -6.2137577e-10, 1.9263992e-10, -2.896207e-11, 1.8105401e-13, 6.1814263e-14, 4.0679142e-14, -4.5581678e-15, -3.0725995e-16, -5.0613008e-17, 5.6534708e-17, -3.5207258e-18, -2.7512125e-19),
    18: (0.0, 9.209684e-06, 1.0061401e-06, -6.5718822e-08, -6.0523136e-09, -7.220118e-10, -1.3662102e-10, -6.1433104e-11, -5.5117273e-12, -5.6187834e-13, -7.9635707e-14, 7.0219332e-15, 1.8155451e-15, 7.8363992e-16, 3.5554626e-16, 3.8921617e-17, -1.0664261e-17, -4.0407211e-19),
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

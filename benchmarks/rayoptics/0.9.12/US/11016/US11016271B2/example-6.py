"""US11016271B2/example-6: seven-element 4 mm f/1.58 miniature lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
HALF_FIELD = 38.43

A = 1.546
B = 1.679
C = 1.646

ROWS = [  # radius (0 is flat), thickness, index at the e line, then K and A4 to A18
    (2.0068, 0.3061, A, -3.5715, 6e-04, 1.7e-03, -3.26e-02, 5.3e-03, 2.7e-02, -2.51e-02, 9.2e-03, -1.3e-03),
    (1.7875, 0.046, None, -9.1496, -6.59e-02, -8.3e-03, 2.08e-02, 3.44e-02, -5.21e-02, 2.31e-02, -3.6e-03, 0),
    (1.5501, 0.6732, A, -2.5622, -1.13e-01, 1.695e-01, -2.165e-01, 3.458e-01, -3.334e-01, 1.719e-01, -4.15e-02, 2.4e-03),
    (26.0899, 0.046, None, -90.0, -1.003e-01, 3.198e-01, -7.886e-01, 1.361e+00, -1.5481e+00, 1.1116e+00, -4.533e-01, 7.85e-02),
    (6.578, 0.2023, B, 0.0, -1.458e-01, 4.526e-01, -9.799e-01, 1.5947e+00, -1.8113e+00, 1.3465e+00, -5.778e-01, 1.07e-01),
    (2.6872, 0.3921, None, 4.6946, -9.06e-02, 2.181e-01, -3.857e-01, 4.25e-01, -2.404e-01, -4.21e-02, 1.403e-01, -5.69e-02),
    (43.1399, 0.287, C, 0.0, -1.25e-01, 1.857e-01, -5.941e-01, 1.161e+00, -1.5655e+00, 1.3554e+00, -7.021e-01, 1.686e-01),
    (16.171, 0.2406, None, 0.0, -2.053e-01, 3.083e-01, -5.902e-01, 7.259e-01, -6.22e-01, 3.607e-01, -1.355e-01, 2.67e-02),
    (2.0832, 0.2483, C, -18.27, -7.25e-02, -1.04e-02, 9.31e-02, -1.203e-01, 5.74e-02, -3.1e-03, -6.8e-03, 1.7e-03),
    (2.1281, 0.343, None, -15.127, -7.76e-02, -2.2e-02, 1.069e-01, -1.279e-01, 7.99e-02, -2.84e-02, 5.4e-03, -4e-04),
    (7.8332, 0.5589, A, 0.0, 3.5e-03, -6.06e-02, 4.5e-02, -2.92e-02, 1.25e-02, -2.9e-03, 3e-04, -2e-05),
    (-1.8272, 0.3478, None, -1.1693, 1.574e-01, -1.53e-01, 9.62e-02, -4.15e-02, 1.26e-02, -2.5e-03, 3e-04, -1e-05),
    (-4.337, 0.331, A, -4.4446, -1.248e-01, -2.09e-02, 6.44e-02, -3.01e-02, 7e-03, -9e-04, 6e-05, -2e-06),
    (1.7397, 0.1457, None, -8.7431, -1.165e-01, 5.2e-02, -1.61e-02, 3.5e-03, -6e-04, 7e-05, -4e-06, 1e-07),
    (0.0, 0.11, 1.519),
    (0.0, 0.5993, None),
]  # fmt: skip


def build(rows, epd, angle, stop):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 4.0 / 1.58, HALF_FIELD, 3)
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, WAVELENGTH)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, WAVELENGTH)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")

out = {"f": focal_length(lens)}
for number in range(1, 8):
    first = 2 * number - 2  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0, 1))
out["ih"] = height
print(json.dumps(out))

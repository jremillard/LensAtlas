"""LensLibrary/Yu2024: water-immersion objective for 0.8 to 1.3 um, f = 20 mm in air. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (800.0, 1050.0, 1300.0)
EPD = 20.0
HEIGHTS = (0.0, 3.0, -3.0)  # paraxial image heights
START = 10.0  # distance from the start of the rays to the first surface

SEAWATER = (InterpolatedMedium("seawater", pairs=list(zip(WAVELENGTHS, (1.3349003, 1.3309927, 1.3269503)))),)
LAH58, LAL21, LAH59 = ("S-LAH58", "Ohara"), ("S-LAL21", "Ohara"), ("S-LAH59", "Ohara")
FPM2, NPH3, BK7 = ("S-FPM2", "Ohara"), ("S-NPH3", "Ohara"), ("N-BK7", "Schott")

ROWS = [  # radius (0 is flat), thickness, material
    (0.0, -1.0, None),  # stop
    (-14.773, 13.669, LAH58),
    (1572.581, 12.899, LAL21),
    (-26.775, 1.692, None),
    (240.655, 7.464, LAH59),
    (-60.321, 5.621, None),
    (47.162, 10.302, FPM2),
    (-41.597, 1.999, NPH3),
    (84.414, 0.5, None),
    (22.719, 8.777, LAH58),
    (45.328, 2.194, None),
    (0.0, 20.006, None),
    (0.0, 0.17, BK7),
    (0.0, 0.35, SEAWATER),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=9.0, flds=[0.0, 9.0, -9.0])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(material or ())])
    if i == 1:
        sm.set_stop()
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod
image_index = abs(data.n_img)
f_air = abs(data.efl) / image_index
sm.gaps[0].thi = START  # the rays start on a plane this far in front
opm.update_model()


def trace_ray(angle, px, py, wavelength):
    """The pupil is the stop, at the first surface. ``angle`` is in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    start = np.array([px * EPD / 2, py * EPD / 2 - math.tan(angle) * START, 0.0])
    return trace.trace(sm, start, direction, wavelength)[0]


def distance(angle, px, py, wavelength):
    try:
        ray = trace_ray(angle, px, py, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(math.atan(height / f_air), r * math.cos(t), r * math.sin(t), w)
    for height in HEIGHTS
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 21)
    for t in np.linspace(0, 2 * math.pi, 73)
)
# Sine of the marginal ray on the axis, times the index of the image medium.
na = image_index * abs(trace_ray(0.0, 0.0, 1.0, WAVELENGTHS[0])[-2][1][1])
print(json.dumps({
    "f_air": float(f_air),
    "na": float(na),
    "zemax_f": float(abs(data.efl)),
    "zemax_ih": float(largest),
}))

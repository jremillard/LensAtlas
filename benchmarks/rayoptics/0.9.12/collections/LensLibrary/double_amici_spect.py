"""LensLibrary/double_amici_spect: double Amici prism and a doublet-type camera lens. RayOptics 0.9.12.

The package only has approximate models of BK7 and BAFN10, so the indices of lens.md are used.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.surface import DecenterData
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (400.0, 500.0, 700.0)
EPD = 20.0
FIELDS = ((0.0, 0.0), (-7.64, 3.0), (7.64, -3.0), (0.0, -7.64), (0.0, 7.64))  # (x, y) in deg
STOP = 7
START = 40.0  # distance from the start of the rays to the first surface


def listed(name, *indices):
    return (InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices))),)


BK7 = listed("BK7", 1.5308485, 1.5214145, 1.513064)
BAFN10 = listed("BAFN10", 1.6960504, 1.6782523, 1.6636895)
SF57, SF10 = ("N-SF57", "Schott"), ("SF10", "Schott")

ROWS = [  # radius (0 is flat), thickness, material, slope dz/dy of a tilted plane
    (0.0, 16.0, None),
    (0.0, 18.48, BK7, 0.3153),
    (0.0, 9.24, SF57, -0.4557),
    (0.0, 9.24, SF57),
    (0.0, 18.48, BK7, 0.4557),
    (0.0, 47.62030473, None, -0.3153),
    (604.72, 8.24, SF10),  # stop
    (69.04, 12.88, BAFN10),
    (-112.88, 155.3984816, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=7.64, flds=[0.0, 7.64])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, material, *slope) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(material or ())])
    if slope:
        # The package's alpha is left-handed; the surface is tilted and the axis is not.
        sm.ifcs[i].decenter = DecenterData("dec and return", alpha=-math.degrees(math.atan(slope[0])))
        sm.ifcs[i].decenter.update()
    if i == STOP:
        sm.set_stop()
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod
sm.gaps[0].thi = START  # the rays start on a plane this far in front
opm.update_model()


def distance(field, px, py, wavelength):
    ax, ay = (math.tan(math.radians(a)) for a in field)
    direction = np.array([ax, ay, 1.0]) / math.sqrt(1 + ax * ax + ay * ay)
    back = data.enp_dist + START
    start = np.array([px * EPD / 2 - ax * back, py * EPD / 2 - ay * back, 0.0])
    try:
        ray, _, _ = trace.trace(sm, start, direction, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(field, r * math.cos(t), r * math.sin(t), w)
    for field in FIELDS
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 21)
    for t in np.linspace(0, 2 * math.pi, 73)
)
print(json.dumps({"zemax_f": float(abs(data.efl)), "zemax_bf": float(data.bfl), "zemax_ih": float(largest)}))

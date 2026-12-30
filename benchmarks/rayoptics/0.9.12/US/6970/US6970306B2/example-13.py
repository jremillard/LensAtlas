"""Phone camera lens of three aspheric lenses with the stop in front, 3.89 mm, f/2.52, example 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.24, -0.0043621, 0.00063679, -0.00050651, 0.0),
    3: (0.0, 0.0026236, -0.005392, 0.00048614, 0.0),
    4: (-6.332, -0.046225, 0.058746, -0.020659, 0.0026978),
    5: (-0.601, 0.020408, 0.015446, -0.00032338, 0.0),
    6: (-5.502, 0.0060663, -0.00026301, 5.0939e-05, 0.0),
    7: (-6.116, -0.0026399, 0.0004771, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.622, None),  # 1
    (2.49, 1.381, 1.606),
    (-113.237, 0.588, None),
    (-1.452, 0.8, 1.935),
    (-2.317, 0.1, None),  # 5
    (1.669, 1.2, 1.606),
    (2.168, 0.826, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.5, None),  # 9
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f1"] = focal_length(build(ROWS[1:3], first=2))
out["f2"] = focal_length(build(ROWS[3:5], first=4))
out["f3"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))

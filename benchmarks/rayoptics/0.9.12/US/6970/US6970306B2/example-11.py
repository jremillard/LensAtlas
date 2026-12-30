"""Phone camera lens of three aspheric lenses with the stop in front, 3.28 mm, f/3, example 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.112, -0.049972, -0.021125, -0.021498, -0.010551),
    3: (-0.261, -0.032111, -0.099061, 0.077325, 0.026413),
    4: (-2.24, -0.29392, 0.31603, -0.13578, 0.05004),
    5: (-0.855, 0.026745, 0.067556, -0.012164, 0.0),
    6: (-4.637, 0.0021345, -0.003859, 0.00031099, 0.0),
    7: (-5.563, -0.0034191, -0.00281, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.299, None),  # 1
    (1.91, 1.403, 1.494),
    (-1.439, 0.235, None),
    (-0.561, 0.7, 1.659),
    (-1.524, 0.1, None),  # 5
    (1.149, 1.029, 1.494),
    (2.347, 0.619, None),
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

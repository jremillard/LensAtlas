# Eyepiece for an electronic viewfinder, 3 elements, 16.3 mm

- lens: US10831016B2/example-3
- source: US10831016B2
- example: Example 3, in text.md
- type: viewfinder eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 16.3
- half_field_deg: 17.15
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Eyepiece optical system and observation
apparatus" by CANON KABUSHIKI KAISHA. It has 3 lens elements. The three lenses are plus, minus and
plus. They move together to set the sight of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Field: object heights up to 4.95.
- No image: the light leaves at -1, 0, -3 and +1 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m in front of the eye; 0.333 m in front of the eye; 1 m behind it. The last
  surface is the pupil of the eye.

| position | object distance | d6 |
|---|---|---|
| 1 | 6.45 | 1.83 |
| 2 | 6.72 | 1.57 |
| 3 | 5.89 | 2.4 |
| 4 | 6.98 | 1.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.89 | 5.93 | 1.694/53.2 |  |
| 2 | -10.11 | 2.78 | air | asphere |
| 3 | -6.27 | 1.75 | 1.636/23.9 | asphere |
| 4 | -25.61 | 0.23 | air |  |
| 5 | 183.26 | 6.56 | 1.694/53.2 |  |
| 6 | -11.34 | d6 | air | asphere |
| 7 | infinity | 0.8 | 1.492/57.4 | plane-parallel plate |
| 8 | infinity | 24 | air |  |
| 9 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.1E-04 | 1.16E-06 | 0 |
| 3 | -1.14 | -1.94E-04 | 1.08E-06 | -1.73E-08 |
| 6 | -0.943 | 2.66E-05 | 4.53E-08 | -1.71E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.3 | mm | 0.0652 | printed | data of Example 3 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.3 | mm | 0.0652 | printed | data of Example 3 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.3 | mm | 0.0652 | printed | data of Example 3 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -3 | 1/m | 0.1 | printed | data of Example 3 in text.md |
| f_4 | focal length | position 4 | 16.3 | mm | 0.0652 | printed | data of Example 3 in text.md |
| dioptre_4 | convergence of the light behind the last surface | at the pupil of the eye, position 4 | 1 | 1/m | 0.1 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The indices are printed with three decimals only, and the focal length with one.
- Surfaces 7 and 8: the patent prints the radius 0.00 for a plane surface.
- Field: the real ray that passes the center of the pupil at 17.15 degrees, position 1, comes from
  the height 4.99 mm of the display. Its half diagonal is printed as 4.95 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
